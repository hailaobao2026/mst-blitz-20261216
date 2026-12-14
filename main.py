import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return "-1"
    n = nums[0]
    if n <= 1:
        return "0"
    need = n - 1
    # Column slices and the index sort run in C; sorting indices by weight
    # beat tuple edges and packed-integer keys on every benchmark shape
    # (practice, dense, repeated weights, chain, star, disconnected).
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    if len(ws) < need:
        return "-1"
    order = sorted(range(len(ws)), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for i in order:
        u = us[i]
        v = vs[i]
        if u == v:
            continue
        pu = parent[u]
        # Same parent (and not u itself) means already one tree.
        if pu == parent[v] and pu != u:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return str(total)
    return "-1"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    try:
        for entry in os.listdir(in_dir):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is None:
        sys.stdout.write(solve(sys.stdin.buffer.read()) + "\n")
        return
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write(answer + "\n")


if __name__ == "__main__":
    main()
