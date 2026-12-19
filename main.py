#!/usr/bin/env python3
"""Cat's Out-of-Office"""
import json, os
from pathlib import Path
ENTRY="Out of office: my human is on vacation, so I'm sleeping on their keyboard until further notice — urgent matters may be knocked off the desk."
def main():
    dirs=[]
    env=os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env: dirs += [Path(env), Path(env)/"output"]
    dirs.append(Path("/output"))
    for d in dirs:
        try:
            d.mkdir(parents=True, exist_ok=True)
            (d/"entry.txt").write_text(ENTRY+"\n",encoding="utf-8")
            (d/"dossier.json").write_text(json.dumps({"title":"Cat's Out-of-Office","entry":ENTRY}),encoding="utf-8")
        except OSError: pass
    print(ENTRY)
if __name__=="__main__": main()
