import sys

data = sys.stdin.buffer.read()
if not data:
    # Fallback for file-based harness (/input/<id>.in -> /output/<id>.out)
    try:
        import os
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        with open("/input/" + names[0], "rb") as f:
            data = f.read()
        out_path = "/output/" + names[0][:-3] + ".out"
    else:
        out_path = None
else:
    out_path = None

parts = []
append = parts.append
single = [bytes((c,)) for c in range(256)]
i, end = 0, len(data)
CH = 1 << 24
while i < end:
    c = data[i]
    if c < 97:  # whitespace / newline
        i += 1
        continue
    i += 1
    n = 0
    while i < end and 48 <= data[i] <= 57:
        n = n * 10 + data[i] - 48
        i += 1
    if n <= CH:
        append(single[c] * n)
    else:
        rep = single[c] * CH
        while n >= CH:
            append(rep)
            n -= CH
        if n:
            append(rep[:n])
result = b"".join(parts) + b"\n"
if out_path:
    import os
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(result)
else:
    sys.stdout.buffer.write(result)
