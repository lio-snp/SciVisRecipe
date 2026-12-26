import json

y = dict(
    synthetic=True,
    N=6,
    C=6,
    H=2,
    W=3,
    channels_per_group=3,
    at_nchw=[0, 0, 0, 0],
    include_all_spatial_positions=True,
    statistics_per={
        "Batch Norm": "same channel, all samples",
        "Layer Norm": "same sample, all channels",
        "Instance Norm": "same sample, same channel",
        "Group Norm": "same sample, same contiguous channel group",
    },
)
with open("data.json", "w") as out:
    out.write(json.dumps(y, indent=2) + "\n")
