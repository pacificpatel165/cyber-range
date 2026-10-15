# Session 3 · Stand up the targets — Deep dive (optional · revisit later)

_Only when you want to go further. The Panel A default (normal bridge + `127.0.0.1` ports) is fine for this lab — this is the "how would I truly cage it" version._

![Three network designs: normal bridge, internal:true, and the reverse-proxy pattern](img/range-networks.svg)

## The mechanism underneath — why `internal: true` blocks *both* directions

When Docker marks a network `internal: true` it does two things in the host's `iptables` (the Linux packet filter):

1. **No NAT (Network Address Translation) masquerade rule** for the subnet → packets from a container have no translated source address to return to, so **outbound** dies.
2. **A `DROP` in the `FORWARD` chain** for traffic entering or leaving that bridge whose other end isn't on the same subnet → this also kills the **inbound** published-port path, because a published port DNATs (Destination NAT) the host's packet to the container and then tries to *forward* it onto the bridge from "outside" the subnet. That forward is dropped.

So the single property "nothing crosses the boundary" cuts **ingress and egress together** — there's no "block out but allow in" switch on an internal network. That's the whole reason Panel B's app is unreachable. The privacy you actually want (not exposed to the LAN) comes from binding the published port to `127.0.0.1`, which is independent of `internal`.

## The reverse-proxy pattern — usable *and* truly no-egress (Panel C)

The trick: put the vulnerable apps on an internal-only network, and add **one** small, trusted container (nginx) that has a foot in both networks. The proxy is the only thing that can be reached from the host and the only thing that could egress; the apps can do neither.

### Files (drop both in `labs/`)

`docker-compose.proxy.yml`:
```yaml
# OWN namespace (project 'cr-phase0-proxy') and OWN container names (cr-p0-*),
# so this experiment groups separately in Docker Desktop and never collides with
# or orphans the core 'cyber-range' range. (It still publishes host ports
# 8080/3000, so bring the core range DOWN first — see "Run it".)
name: cr-phase0-proxy

networks:
  edge:
    name: cr_p0_edge_net
    driver: bridge          # normal bridge — host reaches the proxy here
  internal:
    name: cr_p0_internal_net
    driver: bridge
    internal: true          # apps live here — no way in or out except via the proxy

services:
  proxy:
    image: nginx:1.27-alpine
    container_name: cr-p0-proxy
    ports:
      - "127.0.0.1:8080:8080"   # loopback only
      - "127.0.0.1:3000:3000"
    volumes:
      - ./nginx.range.conf:/etc/nginx/nginx.conf:ro
    networks: [edge, internal]
    depends_on: [dvwa, juice-shop]
    restart: unless-stopped

  dvwa:                         # service name stays 'dvwa' so nginx proxy_pass works
    image: vulnerables/web-dvwa:latest
    container_name: cr-p0-dvwa
    networks: [internal]        # internal ONLY: no published port, no egress
    restart: unless-stopped

  juice-shop:
    image: bkimminich/juice-shop:latest
    container_name: cr-p0-juice
    networks: [internal]
    restart: unless-stopped
```

`nginx.range.conf`:
```nginx
events {}
http {
  # Docker's embedded DNS resolves the service names on cr_internal_net
  server {
    listen 8080;
    location / {
      proxy_pass http://dvwa:80;
      proxy_set_header Host $host;
      proxy_set_header X-Forwarded-For $remote_addr;
    }
  }
  server {
    listen 3000;
    location / {
      proxy_pass http://juice-shop:3000;
      proxy_set_header Host $host;
      proxy_set_header X-Forwarded-For $remote_addr;
    }
  }
}
```

### Run it
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range/labs
docker compose -f docker-compose.proxy.yml up -d
```
> **Separate namespace, but still one-at-a-time on ports.** This lab is its own Compose project (`cr-phase0-proxy`) with its own container names (`cr-p0-*`), so in Docker Desktop it's a distinct group and it will **not** orphan `cr-attacker` or clash names with the core `cyber-range` range. It does still publish host ports `8080`/`3000`, so bring the **core range down first** (`bash range-down.sh`) before `up`-ing this, or the ports collide.

### Tear it down (uninstall the proxy, back to normal)
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range/labs
docker compose -f docker-compose.proxy.yml down   # removes cr-p0-proxy/cr-p0-dvwa/cr-p0-juice + cr_p0_*_net
bash range-up.sh                                   # normal single-network core range again
```

> **Heads-up on egress once you're back on the normal range:** DVWA's base image is Debian 9 "stretch" (end-of-life). Its apt repos were moved to `archive.debian.org`, so `apt-get update` inside DVWA returns **404** even though the network works — the repo is gone, not the internet. Don't install tools into the target anyway; use the attacker box (`bash attack.sh` → `ip`, `ping`, `nmap`). Under this proxy design, apt fails *earlier* — at DNS — because the app has no egress at all (that's the cage, working).

### Prove it (the payoff)
```bash
# 1) Reachable THROUGH the proxy (host → proxy → app). This end-to-end hit alone
#    proves the proxy reaches the apps:
curl -s -o /dev/null -w 'dvwa via proxy:  %{http_code}\n' http://127.0.0.1:8080/   # 302 (redirect to login.php = reached)
curl -s -o /dev/null -w 'juice via proxy: %{http_code}\n' http://127.0.0.1:3000/   # 200

# 2) The app itself CANNOT egress. Use BASH + an IP — not sh, not a hostname:
#    /dev/tcp is a bash feature (dash/sh doesn't have it), and an IP needs no DNS.
docker exec cr-p0-dvwa bash -c 'timeout 5 bash -c ": </dev/tcp/1.1.1.1/53" && echo LEAK || echo caged'
# -> caged   (on cr_p0_internal_net there is no route out)

# 3) The proxy CAN reach the app directly, by name. Fetch login.php (a 200 page) so
#    wget doesn't try to follow DVWA's 302 to a *relative* Location: header:
docker exec cr-p0-proxy sh -c 'wget -q -O /dev/null -T3 http://dvwa/login.php && echo "proxy->dvwa OK"'
# -> proxy->dvwa OK
```
> You should see: `302` + `200`, `caged`, `proxy->dvwa OK`.

> **Two gotchas these commands were written to avoid** (you'll hit them if you use the naive versions):
> - **`sh ... </dev/tcp/...` lies.** `/dev/tcp/HOST/PORT` is a **bash-only** feature. DVWA's `sh` is **dash**, which has no such thing — so `: </dev/tcp/example.com/443` fails with *"cannot open … No such file"* and prints `caged` **even on a box that has full internet**. It gives the right answer here for the wrong reason. Using `bash -c` (DVWA ships bash) makes the socket attempt real; using an **IP** (`1.1.1.1:53`) tests raw TCP egress without depending on DNS.
> - **`wget http://dvwa/` on a redirecting app lies the other way.** DVWA answers `/` with `302 Location: login.php` (a *relative* URL). BusyBox `wget` auto-follows and chokes — *"bad address 'login.php'"* — so it prints **nothing** even though the proxy reached DVWA fine (the 302 came back!). Hitting `/login.php` (a `200`) sidesteps the redirect, so success means success.

If you want a target that doesn't ship bash, test its egress from a box that has `curl`/`wget` instead (e.g. `docker exec cr-p0-proxy sh -c 'wget -q -O /dev/null -T3 https://1.1.1.1/ && echo UP || echo blocked'` — but run that against the *app's* network position, not the proxy's).

### Why it works
`internal` kills the boundary for the apps, so they can't egress. The proxy sits on *both* nets, so it can take your request on the `edge` leg and forward it to the apps over the `internal` leg — a controlled doorway. Only the proxy (trusted nginx, not a vulnerable app) has any path out. This is the smallest real example of **broker / bastion** isolation.

## The architect angle (ties to your world)

This is **egress control / default-deny** at the pod level — exactly what you'll meet again as:
- **Kubernetes NetworkPolicy** (and Cilium) default-deny egress, allowing only a named sidecar/egress gateway out — the same shape as this proxy.
- **Zero-trust segmentation** on a management plane: the vulnerable/unmanaged thing never talks north; a broker does, and it's the only audited path. Maps straight onto NetMind's "least-privilege write-back gate" idea — the device-facing workers are caged, the gate is the one authorised egress.
- **AI/agent sandboxing:** when you run an untrusted model or tool-using agent, you put it on an internal net and front it with a proxy that allow-lists exactly what it may call. Same pattern, different payload.

So the humble two-network + proxy lab is the toy version of a control you'll design for real.

## Go further (optional)
- Add an nginx `location` allow-list so the proxy only forwards specific paths — turn the doorway into a filter.
- Later (Phase 6 / your cloud work): rebuild this isolation with a Kubernetes NetworkPolicy instead of Docker networks and compare the two.
