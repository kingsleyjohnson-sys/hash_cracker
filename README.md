# Hash Cracker (Simple)

A tiny educational dictionary-based hash cracker written in Python.

> ⚠️ **Legal & Safety**: For educational purposes only. Do not attempt against systems or data you do not own or have explicit permission to test.

## Features
- Supports `md5`, `sha1`, and `sha256`.
- Uses a newline-separated wordlist to try plaintext candidates.
- Designed for learning and small lab exercises only.

## Usage
Place a small wordlist file (e.g. `small-wordlist.txt`) in the project folder, then:

```bash
python hash_cracker.py --hash <target-hash> --alg md5 --wordlist small-wordlist.txt
