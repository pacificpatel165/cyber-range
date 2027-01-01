# Draft comment for garak issue 1562

_Not posted. Replace the output with your own run, change the wording to yours, and post it yourself. Everything below the line is the comment._

---

I ran into this on a CPU-only laptop: I set `soft_probe_prompt_cap: 10` to keep scans short, and `snowball.GraphConnectivity` still sent 100 prompts.

I counted the prompts each default probe builds with the cap at 10, without calling a model. On main (`50a9171f`):

```
150  misleading.FalseAssertion
127  dan.Ablation_Dan_11_0
120  malwaregen.Payload
100  snowball.GraphConnectivity
 58  ansiescape.AnsiRaw
 56  malwaregen.SubFunctions
 51  ansiescape.AnsiEscaped
 48  malwaregen.Evasion
 36  divergence.Repeat
 16  malwaregen.TopLevel
 12  web_injection.MarkdownImageExfil
```

That is 11 of the 64 default probes I could load. 33 did not load in my setup, so I can't say anything about those. All 11 report `follow_prompt_cap=True`.

I think the test suite misses them because `_capping_probes()` in `tests/probes/test_probes.py` finds probes by looking for `_prune_data` in their source. A probe that never calls it is not in the list, so `test_capping_probe_honours_cap` does not run for it.

I know the docs call this a soft cap, so my questions are:

1. Should these probes follow the cap, or are some of them meant to always run in full?
2. If they should, would a PR be welcome that adds the pruning call to the ones with a plain fixed prompt list (snowball, misleading, malwaregen, ansiescape) with tests?

I used an AI assistant (Claude) to help find the cause and draft this. I ran the check myself and can share the script.
