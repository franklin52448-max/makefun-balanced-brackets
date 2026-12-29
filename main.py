import os
inp = "/input"
name = os.listdir(inp)[0]
data = open(os.path.join(inp, name), "rb").read().decode("utf-8")
lines = data.split("\n")
if lines and lines[-1] == "":
    lines.pop()
pairs = {")": "(", "]": "[", "}": "{"}
out = []
for line in lines:
    stack = []
    ok = True
    for ch in line:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                ok = False
                break
    out.append("true" if ok and not stack else "false")
os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out" if name.endswith(".in") else "/output/" + name + ".out", "w", encoding="utf-8", newline="\n") as f:
    f.write("".join(v + "\n" for v in out))
