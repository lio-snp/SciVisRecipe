import json, numpy as np

u = np.array(
    [
        [[1, 2, 1], [2, 3, 3]],
        [[2, 0, 1], [0, 2, 1]],
        [[1, 1, 0], [2, 0, 2]],
        [[0, 0, 2], [2, 2, 0]],
    ]
)
z = u.mean((1, 2))
a = np.array([[1, -1, 0.5, 0], [0, 1, 1, -1]])
b = np.array([[1, 0], [0, -1], [1, -1], [-1, 1]])
s = 1 / (1 + np.exp(-b @ np.maximum(0, a @ z)))
y = dict(
    synthetic=True,
    axes="C,H,W",
    X="single example, input to unspecified feature transform",
    **{
        k: v.round(6).tolist()
        for k, v in dict(U=u, z=z, W1=a, W2=b, s=s, Y=u * s[:, None, None]).items()
    }
)
with open("data.json", "w") as out:
    out.write(json.dumps(y, indent=2) + "\n")
