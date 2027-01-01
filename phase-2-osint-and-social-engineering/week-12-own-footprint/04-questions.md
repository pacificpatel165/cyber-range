# Week 12 · Your own footprint: Questions

Answer from memory first, then open each level.

## Basic

<details><summary>1. What does OSINT mean?</summary>

Open Source Intelligence: learning something from information that anybody can read. "Open source" here has nothing to do with open source software.
</details>

<details><summary>2. Where does the email address in a Git commit come from?</summary>

From your own setting, `user.email`. Git does not check it. That also means anyone can write **any** name and address in a commit.
</details>

## Mid

<details><summary>3. You deleted a file with a token and pushed. Is the problem solved?</summary>

No. The old commit still holds the file, and somebody may have copied it already. Cancel the token at the provider. That is the only step that really helps.
</details>

<details><summary>4. Why use a private browser window for the search?</summary>

Logged in, you see your own hidden posts and results that are chosen for you. A private window is closer to what a stranger sees.
</details>

<details><summary>5. Why is the same username on every site a risk?</summary>

It joins accounts together. A harmless hobby forum and your work profile become one person with one story.
</details>

## Advanced

<details><summary>6. When is rewriting Git history worth it?</summary>

When the content itself must go, such as a customer's data, and only after every key in it was changed. Plan it with everybody who has a clone. For your own email address the cost is usually higher than the gain.
</details>

<details><summary>7. Anyone can put your name on a commit. How can you prove which ones are yours?</summary>

Sign them, with GPG (GNU Privacy Guard) or an SSH (Secure Shell) key. GitHub then shows **Verified**. The signature proves who held the key, not that the code is good.
</details>

<details><summary>8. Your company wants to check what staff reveal online. What do you advise?</summary>

Check the **company's** exposure: job adverts, documents, its own pages. Do not collect files about employees. Explain the risk, offer a self-check like this one, and get legal advice first. In India, personal data is covered by the DPDP Act (Digital Personal Data Protection Act, 2023).
</details>

> Score yourself: Basic = you know the words. Mid = you can protect yourself. Advanced = you can advise a team.
