#!/usr/bin/env python3
"""Gray-Scott reaction-diffusion model — pattern formation."""
import sys

def gray_scott(w=40, h=20, steps=1000, Du=0.16, Dv=0.08, f=0.035, k=0.065):
    U = [[1.0]*w for _ in range(h)]; V = [[0.0]*w for _ in range(h)]
    # Seed center
    for y in range(h//2-2, h//2+2):
        for x in range(w//2-2, w//2+2):
            U[y][x] = 0.5; V[y][x] = 0.25
    dt = 1.0
    for _ in range(steps):
        nU = [[0]*w for _ in range(h)]; nV = [[0]*w for _ in range(h)]
        for y in range(h):
            for x in range(w):
                lu = (U[(y-1)%h][x]+U[(y+1)%h][x]+U[y][(x-1)%w]+U[y][(x+1)%w]-4*U[y][x])
                lv = (V[(y-1)%h][x]+V[(y+1)%h][x]+V[y][(x-1)%w]+V[y][(x+1)%w]-4*V[y][x])
                uvv = U[y][x]*V[y][x]*V[y][x]
                nU[y][x] = U[y][x] + dt*(Du*lu - uvv + f*(1-U[y][x]))
                nV[y][x] = V[y][x] + dt*(Dv*lv + uvv - (f+k)*V[y][x])
                nU[y][x] = max(0,min(1,nU[y][x])); nV[y][x] = max(0,min(1,nV[y][x]))
        U, V = nU, nV
    return U, V

def main():
    U, V = gray_scott(50, 25, 2000)
    chars = " ·░▒▓█"
    print("Gray-Scott Reaction-Diffusion (V channel):")
    for row in V:
        print("".join(chars[min(int(v*5),5)] for v in row))

if __name__ == "__main__": main()
