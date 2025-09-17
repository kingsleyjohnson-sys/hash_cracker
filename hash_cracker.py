#!/usr/bin/env python3
"""
hash_cracker.py
A simple dictionary-based hash cracker for learning purposes.

Supported algorithms (via hashlib): md5, sha1, sha256

Usage examples:
    python hash_cracker.py --hash 5d41402abc4b2a76b9719d911017c592 --alg md5 --wordlist small-wordlist.txt
"""

import hashlib
import argparse
import sys
from pathlib import Path

SUPPORTED = {"md5", "sha1", "sha256"}

def hash_string(s: str, alg: str) -> str:
    b = s.encode("utf-8")
    if alg == "md5":
        return hashlib.md5(b).hexdigest()
    if alg == "sha1":
        return hashlib.sha1(b).hexdigest()
    if alg == "sha256":
        return hashlib.sha256(b).hexdigest()
    raise ValueError("Unsupported algorithm")

def crack_hash(target_hash: str, alg: str, wordlist_path: Path):
    if alg not in SUPPORTED:
        print(f"Unsupported algorithm: {alg}. Supported: {', '.join(SUPPORTED)}")
        return None

    if not wordlist_path.exists():
        print(f"Wordlist not found: {wordlist_path}")
        return None

    target_hash = target_hash.lower().strip()
    print(f"Starting dictionary attack: algorithm={alg}, wordlist={wordlist_path}, target={target_hash[:8]}...")

    with wordlist_path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            word = line.rstrip("\n\r")
            if not word:
                continue
            candidate_hash = hash_string(word, alg)
            if candidate_hash == target_hash:
                return word
    return None

def main():
    parser = argparse.ArgumentParser(description="Simple dictionary-based hash cracker (educational).")
    parser.add_argument("--hash", "-H", required=True, help="Target hash (hex string)")
    parser.add_argument("--alg", "-a", default="md5", choices=sorted(SUPPORTED), help="Hash algorithm (md5, sha1, sha256)")
    parser.add_argument("--wordlist", "-w", default="small-wordlist.txt", help="Path to a newline-separated wordlist file")
    args = parser.parse_args()

    wordlist = Path(args.wordlist)

    result = crack_hash(args.hash, args.alg, wordlist)
    if result is not None:
        print(f"[+] Cracked! Plaintext: {result}")
    else:
        print("[-] Not found in wordlist. Try a larger wordlist or different algorithm.")

if __name__ == "__main__":
    main()
