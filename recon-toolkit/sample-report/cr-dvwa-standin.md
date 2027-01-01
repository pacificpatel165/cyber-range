> **Sample from a test, not from the real range.** It was made against stand-in servers built to answer like `cr-dvwa`, with a 615-word list. Your own run belongs beside it as `my-cr-dvwa.md`.

# Recon report: cr-dvwa

Address 172.19.0.4 · started 2026-12-31T12:04:00+00:00 · word list words.txt (615 words)

## Findings

| Finding | Evidence | Fix |
| --- | --- | --- |
| Scripts can read a cookie | port 80: PHPSESSID has no HttpOnly | Set HttpOnly, SameSite and, with HTTPS, Secure |
| Browser protections are missing | port 80: no content-security-policy, x-frame-options, x-content-type-options | Send these headers from the web server |
| The server tells its version | port 80: Apache/2.4.58 (Ubuntu) | Apache: ServerTokens Prod. Then patch: hiding is not fixing |
| Folders list their files | port 80: /config, /docs, /external | Turn off directory listing (Apache: Options -Indexes) |
| A setup or source file is public | port 80: /.gitignore, /php.ini | Move it out of the web root, or deny it |

## Open ports

| Port | nmap says | Version | Speaks HTTP |
| --- | --- | --- | --- |
| 80/tcp | http | Apache httpd 2.4.58 | yes |

## Web server on port 80

- Answer to `/`: 302, sends you to http://cr-dvwa/login.php
- Title: 302 Found
- Server header: Apache/2.4.58 (Ubuntu)
- Methods: not stated
- Unknown paths: honest 404 (filter `-fc 404`)

| Path | Status | Size | Lists files |
| --- | --- | --- | --- |
| /.gitignore | 200 | 2 |  |
| /.htaccess | 403 | 199 |  |
| /config | 301 | 230 | yes |
| /docs | 301 | 228 | yes |
| /external | 301 | 232 | yes |
| /login.php | 200 | 27 |  |
| /php.ini | 200 | 23 |  |
| /robots.txt | 200 | 14 |  |
