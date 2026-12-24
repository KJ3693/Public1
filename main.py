import os
import sys

def decode(data):
    buf = bytearray()
    i, L = 0, len(data)
    CHUNK = 1 << 20
    while i < L:
        c = data[i]
        if c in (10, 13, 32, 9):
            i += 1
            continue
        i += 1
        n = 0
        while i < L and 48 <= data[i] <= 57:
            n = n * 10 + data[i] - 48
            i += 1
        if n:
            if n <= CHUNK:
                buf.extend(bytes((c,)) * n)
            else:
                rep = bytes((c,)) * CHUNK
                while n >= CHUNK:
                    buf.extend(rep)
                    n -= CHUNK
                if n:
                    buf.extend(rep[:n])
    return bytes(buf) + b"\n"

def main():
    in_dir = "/input"
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            os.makedirs("/output", exist_ok=True)
            with open(os.path.join("/output", name[:-3] + ".out"), "wb") as f:
                f.write(decode(data))
            return
    sys.stdout.buffer.write(decode(sys.stdin.buffer.read()))

if __name__ == "__main__":
    main()
