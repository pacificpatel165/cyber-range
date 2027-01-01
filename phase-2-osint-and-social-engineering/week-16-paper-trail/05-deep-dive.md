# Week 16 · Paper trail: Deep dive (optional)

## The chain, in the language of the job
Security teams describe this with [MITRE ATT&CK](https://attack.mitre.org/tactics/TA0043/), a public catalogue of attacker behaviour. ATT&CK means Adversarial Tactics, Techniques and Common Knowledge. The case fits these techniques:

| Fact | Technique | Number |
| --- | --- | --- |
| job advert, team page, posts | Search Open Websites/Domains | T1593 |
| roles and who decides | Gather Victim Org Information | T1591 |
| login pattern | Gather Victim Identity Information | T1589 |
| DNS and certificates | Search Open Technical Databases | T1596 |
| product version | Gather Victim Host Information | T1592 |

All of these belong to one tactic, **Reconnaissance**. The defender sees almost none of it. That is why the defence here is "publish less" and "make rules", and not "detect".

## Think in graphs
Draw each fact as a point, and a line when two facts help each other. Points with many lines are the important ones. In the case, "who approves payments" has the most lines. This is the same idea as finding the critical node in a network: remove the node that connects the most, not the one that looks the worst.

## Three answers, one more time

| Answer | Example | Works when |
| --- | --- | --- |
| Remove | take the version out of the advert | nobody copied it yet |
| Change | switch off `old-vpn` | the fact is public for good |
| Rule | call back before a new bank account | always, even against unknown leaks |

## How a real engagement differs
- A **written scope**: which company, which names, which sources, which dates.
- **Personal data** of staff is collected as little as possible, stored encrypted and deleted after the report.
- The report shows **patterns** ("two engineers posted internal names"), not people to blame.
- Findings go to one contact person, not to a group mail.

## Where AI fits
Give a **local** model the eight files and ask: "Which facts together are dangerous?" Compare with your own chain. A model is good at finding links, and weak at knowing which ones matter to this business. Then ask it to rewrite the job advert without the risky parts. That is a use a small company can have tomorrow.

## Go further
- Write a ninth fact into your copy that is dangerous **only** together with another one. Let a friend find it.
- Put the check into a script that runs `left`, the gate and the mail check, and fails if anything got worse.
