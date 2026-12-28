"""White balance + colour (less yellow, white sheets, skin kept natural). Usage: python3 -I tools/grade.py -> tools/cool.cube, used by render4k.sh and the cover"""
import numpy as np, cv2, sys
P=__import__("os").path.dirname(__import__("os").path.realpath(__file__))+"/"
def look(rgb, room=1):  # rgb 0..1 -> rgb 0..1
    L=np.array([.2126,.7152,.0722]); sm=lambda x:x*x*(3-2*x)
    def hsv(a):
        mx=a.max(-1); c=mx-a.min(-1); r,g,b=a[...,0],a[...,1],a[...,2]
        return np.where(mx==r,((g-b)/(c+1e-6))%6,np.where(mx==g,(b-r)/(c+1e-6)+2,(r-g)/(c+1e-6)+4))*60, c/(mx+1e-6)
    h0,s0=hsv(rgb); d=np.where(h0>180,h0-360,h0)
    skin0=(sm(np.clip((d+30)/12,0,1))*sm(np.clip((38-d)/26,0,1))*sm(np.clip((s0-0.05)/0.07,0,1)))[...,None]      # skin and lips keep their warmth
    a=rgb*(np.array([0.925,0.98,1.13])*(1-skin0)+np.array([0.985,0.995,1.005])*skin0)
    a*=((rgb@L)[...,None]+1e-6)/((a@L)[...,None]+1e-6)
    y0=(a@L)[...,None]; a*=(y0**0.93+1e-6)/(y0+1e-6)*(1-0.03*sm(np.clip((y0-0.75)/0.25,0,1)))   # a little brighter in the middle, whites held
    a=np.clip(a,0,1); y=(a@[.2126,.7152,.0722])[...,None]; mx=a.max(-1); mn=a.min(-1); c=mx-mn; s=c/(mx+1e-6)
    r,g,b=a[...,0],a[...,1],a[...,2]; h=np.where(mx==r,((g-b)/(c+1e-6))%6,np.where(mx==g,(b-r)/(c+1e-6)+2,(r-g)/(c+1e-6)+4))*60
    bump=lambda x,l,p,q,u: np.clip(np.minimum((x-l)/(p-l),(u-x)/(u-q)),0,1)
    sm=lambda x:x*x*(3-2*x)
    yel=sm(bump(h,6,40,70,100))*sm(np.clip((0.72-s)/0.2,0,1))       # beige / cream / wall, not the bright yellow pack
    skin=sm(bump(h,2,12,22,34))
    blu=sm(bump(h,205,225,275,300))*sm(np.clip((0.45-s)/0.2,0,1))   # white sheets must not go lilac
    k=1-0.55*yel*(1-skin0[...,0])-0.0*skin-0.62*blu
    a=y+(a-y)*k[...,None]
    return np.clip(a,0,1)
if __name__=='__main__':
    n=33; g=np.linspace(0,1,n); B,G,R=np.meshgrid(g,g,g,indexing='ij'); t=look(np.stack([R,G,B],-1).reshape(-1,3))
    open(P+'cool.cube','w').write('LUT_3D_SIZE 33\n'+'\n'.join('%.5f %.5f %.5f'%tuple(x) for x in t)+'\n')
