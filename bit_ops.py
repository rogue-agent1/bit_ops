#!/usr/bin/env python3
"""Bit manipulation toolkit — operations, counting, tricks."""
import sys
def analyze(n):
    print(f"Decimal:  {n}")
    print(f"Binary:   {bin(n)}")
    print(f"Hex:      {hex(n)}")
    print(f"Octal:    {oct(n)}")
    print(f"Bits set: {bin(n).count('1')}")
    print(f"Bit len:  {n.bit_length()}")
    print(f"Power of 2: {n > 0 and (n & (n-1)) == 0}")
    if n > 0:
        print(f"Next pow2: {1 << n.bit_length()}")
        print(f"Lowest bit: {n & -n}")
if __name__ == "__main__":
    if len(sys.argv) < 2:
        for n in [0, 1, 7, 42, 255, 1024]: analyze(n); print()
    elif len(sys.argv) == 2:
        analyze(int(sys.argv[1], 0))
    else:
        a, op, b = int(sys.argv[1], 0), sys.argv[2], int(sys.argv[3], 0)
        ops = {"and": a&b, "or": a|b, "xor": a^b, "<<": a<<b, ">>": a>>b}
        print(f"{a} {op} {b} = {ops.get(op, 'unknown')} ({bin(ops.get(op, 0))})")
