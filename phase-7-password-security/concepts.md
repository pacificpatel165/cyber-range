# Phase 7: Password security, the concepts

Read this first, then practise. Topic list and places to learn: [README.md](README.md). Facts checked on 1 January 2027.

---

## Contents

- [Week 61: How passwords should be stored](#week-61-how-passwords-should-be-stored)
- [Week 62: Offline guessing, and why length wins](#week-62-offline-guessing-and-why-length-wins)
- [Week 63: Online guessing](#week-63-online-guessing)
- [Week 64: A modern password policy](#week-64-a-modern-password-policy)
- [Interview questions](#interview-questions)

---

## Week 61: How passwords should be stored

| Way of storing | If the database is stolen |
| --- | --- |
| Plain text | All passwords are known at once |
| Encrypted | All are known, if the key was stolen too |
| Fast hash (MD5, SHA-256) | Billions of guesses per second on a graphics card |
| Fast hash with **salt** | Each user must be guessed separately, but each guess is still fast |
| **Slow hash with salt** | Each guess costs real time and memory. **This is correct** |

**Hash or encryption?** Encryption can be reversed with a key. A hash cannot. To check a login, you hash the new input and compare.

| Slow hash | Remark |
| --- | --- |
| **Argon2id** | First choice for new systems. Also costs memory |
| scrypt | Good, if Argon2id is missing |
| bcrypt | Fine in older systems. Uses only the first 72 bytes |
| PBKDF2 | When a standard such as FIPS demands it |

Take the current settings from the [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

**See the difference yourself.** In the **Ubuntu** window:

```bash
python3 - <<'PY'
import hashlib, os, time
def per_second(f, n):
    t = time.perf_counter()
    for _ in range(n): f()
    return n / (time.perf_counter() - t)
salt = os.urandom(16)
fast = per_second(lambda: hashlib.sha256(salt + b"test").digest(), 200_000)
slow = per_second(lambda: hashlib.scrypt(b"test", salt=salt, n=2**15, r=8, p=3, maxmem=2**27), 5)
print(f"SHA-256: {fast:,.0f} per second\nscrypt:  {slow:,.1f} per second\nscrypt is {fast/slow:,.0f} times slower")
PY
```

✅ **You should see** SHA-256 at hundreds of thousands per second or more, and scrypt at only a few. A user does not notice a fraction of a second. Someone who must try a billion guesses does.

## Week 62: Offline guessing, and why length wins

**Offline** means the attacker already has the stolen hashes and guesses on his own computer. Your login limits do not help there. Only slow hashes and good passwords do.

Guessing does not start at `aaaa`. It starts with leaked passwords, then words with usual changes: a capital letter first, a year and `!` at the end. So `Summer2026!` passes most company rules and is still weak.

| Password | Number of possibilities |
| --- | --- |
| 8 random lower-case letters | 26⁸, about 2 × 10¹¹ |
| 8 random characters of all kinds | 95⁸, about 7 × 10¹⁵ |
| 15 random lower-case letters | 26¹⁵, about 2 × 10²¹ |
| 5 random words from a list of 7776 | 7776⁵, about 3 × 10¹⁹ |

Length beats symbols. The word **random** is important: a famous sentence is long, but it is not random.

## Week 63: Online guessing

**Online** means trying at the real login page.

| Kind | Pattern in the log | Defence |
| --- | --- | --- |
| Brute force | One account, many passwords | Slow down after failures |
| **Password spraying** | Many accounts, one common password each | Count failures per address and for the whole system, not only per account |
| **Credential stuffing** | Real pairs from another company's leak | Leaked-password check, MFA |

Locking an account forever after three tries is a gift: now anyone can lock your users out. Slowing down is better.

## Week 64: A modern password policy

From NIST SP 800-63B, revision 4 (2025):

| Old habit | Today |
| --- | --- |
| At least 8 characters | At least **15** if the password is the only proof. At least 8 when used with MFA |
| Must have symbol, number, capital | **No** such rules |
| Change every 90 days | Change **only** when there is a sign of a leak |
| | Compare new passwords with a list of common and leaked ones |
| No pasting | Allow pasting, so password managers work |

**MFA, from weakest to strongest:** code by SMS, code from an app, push message with a number to type, then **passkey** or security key. A passkey is tied to the real website address, so it does not work on a false page. That makes it resistant to phishing.

**Write your deliverable:** put this on one page in `password-security.md`, for a company of 20 people: storage, policy, MFA, password manager, and what to do after a leak.

## Interview questions

<details><summary>What does a salt do, and what does it not do?</summary>

It makes equal passwords look different and makes prepared tables useless. It does not make a guess slower, and it does not have to be secret. The slow hash does the slowing.
</details>

<details><summary>A company changes passwords every 60 days. Your advice?</summary>

Stop it, because people then choose weak patterns such as a counter at the end. Use longer passwords, a check against leaked ones, MFA, and a change only when there is a sign of a leak.
</details>
