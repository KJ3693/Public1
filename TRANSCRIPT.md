# Build transcript

- Read the bounty kit RULES.txt: graders run `python3 main.py`, read the single /input/<id>.in file and expect /output/<id>.out; stdin/stdout are not used. Repo at most 1 MiB, Python standard library only.
- DeepSeek v4-pro wrote the fast decoder core: single pass over bytes, manual digit parsing, chunked repetition for large counts.
- Adapted the entry point to the /input -> /output file contract, keeping stdin/stdout as a local fallback.
- Verified against kit examples ex1-ex4 and a3b2c10 -> aaabbcccccccccc; 200k random pairs (about 100MB output) decoded in about 0.66s locally.
