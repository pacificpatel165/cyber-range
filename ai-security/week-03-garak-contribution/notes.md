# AI Week 3 · Your first garak contribution: Notes

> Your space is **My capture** below. Claude never touches it.

## My capture
<!-- Your cap_check output, what _prune_data does in your own words, the link to your comment, and the reply. -->

---

## Running reference

| Thing | What it does | Watch out |
| --- | --- | --- |
| `soft_probe_prompt_cap` | Limit on prompts per probe | Soft: some probes ignore it |
| `follow_prompt_cap` | Per-probe switch for the cap | `True` on probes that never check it |
| `_prune_data()` | Cuts a probe's prompt list at random down to the cap | Must run after the list is built |
| `PYTHONPATH=$PWD` | Uses the garak copy in this folder | Forget it and you test the installed version |
| `git commit -s` | Adds `Signed-off-by` | garak wants it on every commit |

## Takeaways
- Search closed issues too. This topic was in one.
- "What the test cannot see" is often a better finding than the bug.
- Ask before you code. A maintainer's yes saves everybody's time.
