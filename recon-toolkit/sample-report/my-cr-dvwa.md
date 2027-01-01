# Recon report: cr-dvwa

Address 172.19.0.2 · started 2027-01-01T14:36:43+00:00 · word list common.txt (4750 words)

## Findings

| Finding | Evidence | Fix |
| --- | --- | --- |
| Scripts can read a cookie | port 80: PHPSESSID, security has no HttpOnly | Set HttpOnly, SameSite and, with HTTPS, Secure |
| Browser protections are missing | port 80: no content-security-policy, x-frame-options, x-content-type-options | Send these headers from the web server |
| The server tells its version | port 80: Apache/2.4.25 (Debian) | Apache: ServerTokens Prod. Then patch: hiding is not fixing |
| A setup or source file is public | port 80: /.gitignore, /php.ini | Move it out of the web root, or deny it |

## Open ports

| Port | nmap says | Version | Speaks HTTP |
| --- | --- | --- | --- |
| 80/tcp | http | Apache httpd 2.4.25 | yes |

## Web server on port 80

- Answer to `/`: 302, sends you to login.php
- Title: -
- Server header: Apache/2.4.25 (Debian)
- Methods: not stated
- Unknown paths: honest 404 (filter `-fc 404`)

| Path | Status | Size | Lists files |
| --- | --- | --- | --- |
| /.gitignore | 200 | 57 |  |
| /.hta | 403 | 286 |  |
| /.htaccess | 403 | 291 |  |
| /.htpasswd | 403 | 291 |  |
| /config | 301 | 303 |  |
| /docs | 301 | 301 |  |
| /external | 301 | 305 |  |
| /favicon.ico | 200 | 1406 |  |
| /index.php | 302 | 0 |  |
| /php.ini | 200 | 148 |  |
| /phpinfo.php | 302 | 0 |  |
| /robots.txt | 200 | 26 |  |
| /server-status | 403 | 295 |  |

## Summary
I tested one training web server in my own lab. I found 5 problems and fixed 1.
The most serious one left is ..because

## Proof of the fix
Before: /config, /docs and /external listed their files.
After switching off directory listing: they no longer do. Port 80 is still open.

## Not tested
- Pages behind the login
- UDP ports
- Pages that are not in the word list, such as setup.php
