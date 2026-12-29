from pathlib import Path
import json

name = "G D I C E B J F A H".split()
pre = [942, 980, 1011, 1060, 1102, 1139, 1180, 1221, 1260, 1300]
step = [32, -2, 24, 1, 19, 0, -1, 17, 11, 29]
a = [dict(specimen=k, before=x, released=x + dx) for k, x, dx in zip(name, pre, step)]
Path("data.json").write_text(
    json.dumps(dict(unit="kHz", synthetic=True, pairs=a[::2] + a[1::2]), indent=2)
)
