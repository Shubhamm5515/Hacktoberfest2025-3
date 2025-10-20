#!/usr/bin/env python3
# cipher_tool.py
import sys
import string

ALPH = string.ascii_uppercase

def caesar(text, shift, decrypt=False):
    if decrypt: shift = -shift
    res = []
    for ch in text:
        if ch.upper() in ALPH:
            idx = ALPH.index(ch.upper())
            new = ALPH[(idx + shift) % 26]
            res.append(new if ch.isupper() else new.lower())
        else:
            res.append(ch)
    return ''.join(res)

def vigenere(text, key, decrypt=False):
    res = []
    key = [k.upper() for k in key if k.isalpha()]
    if not key:
        raise ValueError("Key must contain letters.")
    ki = 0
    for ch in text:
        if ch.upper() in ALPH:
            shift = ALPH.index(key[ki % len(key)])
            if decrypt:
                shift = -shift
            base_idx = ALPH.index(ch.upper())
            new = ALPH[(base_idx + shift) % 26]
            res.append(new if ch.isupper() else new.lower())
            ki += 1
        else:
            res.append(ch)
    return ''.join(res)

def help_msg():
    print("""Usage examples:
  python cipher_tool.py caesar 3 "Hello World"
  python cipher_tool.py caesar -d 3 "Khoor"
  python cipher_tool.py vigenere KEY "attack at dawn"
  python cipher_tool.py vigenere -d KEY "encrypted"
Flags:
  -d    decrypt mode
""")

def main(argv):
    if len(argv) < 3:
        help_msg(); return
    mode = argv[1].lower()
    decrypt = False
    idx = 2
    if argv[2] == "-d":
        decrypt = True
        idx = 3
    if mode == "caesar" and len(argv) > idx:
        shift = int(argv[idx])
        text = " ".join(argv[idx+1:])
        print(caesar(text, shift, decrypt=decrypt))
    elif mode == "vigenere" and len(argv) > idx:
        key = argv[idx]
        text = " ".join(argv[idx+1:])
        print(vigenere(text, key, decrypt=decrypt))
    else:
        help_msg()

if __name__ == "__main__":
    main(sys.argv)
