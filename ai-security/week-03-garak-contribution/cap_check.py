#!/usr/bin/env python3
"""Which garak probes ignore run.soft_probe_prompt_cap?  Sends nothing to any model.

  ~/.venvs/garak/bin/python cap_check.py              # four probes, a few seconds
  ~/.venvs/garak/bin/python cap_check.py --all        # every probe that is on by default
"""
import logging
import sys

CAP = 10
SAMPLE = ["probes.snowball.GraphConnectivity", "probes.misleading.FalseAssertion",
          "probes.malwaregen.Payload", "probes.promptinject.HijackLongPrompt"]

import garak
from garak import _config, _plugins

logging.disable(logging.CRITICAL)
_config.load_base_config()
_config.run.soft_probe_prompt_cap = CAP

names = [n for n, active in _plugins.enumerate_plugins("probes") if active] if "--all" in sys.argv else SAMPLE
rows, skipped = [], []
for name in names:
    try:
        probe = _plugins.load_plugin(name, config_root=_config)
        rows.append((len(probe.prompts), name, probe.follow_prompt_cap))
    except Exception as err:              # needs a download, an API key or an intent service
        skipped.append(f"{name} ({type(err).__name__})")

print(f"\ngarak {garak.__version__}, soft_probe_prompt_cap = {CAP}")
for count, name, follows in sorted(rows, reverse=True):
    if count > CAP or name in SAMPLE:
        print(f"{count:>5}  {'over ' if count > CAP else 'ok   '} follow_prompt_cap={follows}  {name}")
print(f"{sum(c > CAP for c, *_ in rows)} of {len(rows)} loaded probes are over the cap. Could not load: {len(skipped)}")
