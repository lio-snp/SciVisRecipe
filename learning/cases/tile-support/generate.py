import json

y = dict(
    synthetic=True,
    input="one draw from 100 independent uniform coordinates on [-1,1]",
    projected_HWC=[4, 4, 1024],
    layers_HWC=[[8, 8, 512], [16, 16, 256], [32, 32, 128], [64, 64, 3]],
    operation="transposed convolution",
    kernel=5,
    stride=2,
    padding=2,
    output_padding=1,
)
with open("data.json", "w") as out:
    out.write(json.dumps(y, indent=2) + "\n")
