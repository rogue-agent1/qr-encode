#!/usr/bin/env python3
"""qr_encode - Simple QR-like barcode generator."""
import sys, argparse, json, hashlib

def encode(data, size=21):
    h = hashlib.sha256(data.encode()).digest()
    grid = [[0]*size for _ in range(size)]
    for r in range(size):
        for c in range(size):
            idx = (r * size + c) % len(h)
            bit = (h[idx] >> ((r * size + c) // len(h)) % 8) & 1
            grid[r][c] = bit
    for i in range(7):
        for j in range(7):
            is_border = i == 0 or i == 6 or j == 0 or j == 6
            is_inner = 2 <= i <= 4 and 2 <= j <= 4
            val = 1 if (is_border or is_inner) else 0
            grid[i][j] = val
            grid[i][size-1-j] = val
            grid[size-1-i][j] = val
    return grid

def render(grid, block="██", space="  "):
    return "
".join("".join(block if c else space for c in row) for row in grid)

def main():
    p = argparse.ArgumentParser(description="QR-like encoder")
    p.add_argument("data")
    p.add_argument("--size", type=int, default=21)
    p.add_argument("--json", action="store_true")
    args = p.parse_args()
    grid = encode(args.data, args.size)
    if args.json:
        print(json.dumps({"data": args.data, "size": args.size, "grid": grid}))
    else:
        print(render(grid))

if __name__ == "__main__": main()
