#!/usr/bin/env python3
"""Reaction-diffusion — Gray-Scott model simulation."""
import sys, random
def simulate(w=60, h=30, steps=500, feed=0.055, kill=0.062):
    Du,Dv=0.16,0.08; dt=1.0
    u=[[1.0]*w for _ in range(h)]; v=[[0.0]*w for _ in range(h)]
    # Seed center
    for r in range(h//2-3,h//2+3):
        for c in range(w//2-3,w//2+3):
            u[r][c]=0.5; v[r][c]=0.25+random.random()*0.01
    for _ in range(steps):
        nu=[[0.0]*w for _ in range(h)]; nv=[[0.0]*w for _ in range(h)]
        for r in range(1,h-1):
            for c in range(1,w-1):
                lap_u=u[r-1][c]+u[r+1][c]+u[r][c-1]+u[r][c+1]-4*u[r][c]
                lap_v=v[r-1][c]+v[r+1][c]+v[r][c-1]+v[r][c+1]-4*v[r][c]
                uvv=u[r][c]*v[r][c]*v[r][c]
                nu[r][c]=u[r][c]+(Du*lap_u-uvv+feed*(1-u[r][c]))*dt
                nv[r][c]=v[r][c]+(Dv*lap_v+uvv-(feed+kill)*v[r][c])*dt
        u,v=nu,nv
    chars=" .:-=+*#%@"
    for r in range(h):
        print("".join(chars[min(len(chars)-1,int(v[r][c]*10))] for c in range(w)))
def cli():
    steps=int(sys.argv[1]) if len(sys.argv)>1 else 300
    simulate(steps=steps)
if __name__=="__main__": cli()
