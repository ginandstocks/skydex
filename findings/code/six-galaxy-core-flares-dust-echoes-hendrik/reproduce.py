"""Recomputes the numbers of this entry from the CSV files in this folder (numpy only)."""
import csv,os,math
import numpy as np
D=os.path.dirname(os.path.abspath(__file__))
def rd(f):
    return list(csv.DictReader(open(os.path.join(D,f))))
def num(r,k):
    return np.array([float(x[k]) if x[k] not in ("","nan") else np.nan for x in r])
for o in rd("objects.csv"):
    g=rd(o["id"]+"_gaia.csv");n=rd(o["id"]+"_neowise.csv");t,G=num(g,"mjd_tcb"),num(g,"G");i=int(np.argmin(G));v=t<t[i]-150;b=np.median(G[v]) if v.sum()>1 else G[:2].max()
    m=num(n,"mjd");w=num(n,"w2_flux_dn");e=num(n,"w2_err_dn");q=np.median(w[m<t[i]-120]);k=int(np.argmax(w));z=float(o["z"]);x=np.linspace(0,z,1001);DM=5*math.log10(299792.458/70*np.trapezoid(1/np.sqrt(.3*(1+x)**3+.7),x)*(1+z))+25
    print("%s: G %.2f -> %.2f (%.1f times), M = %.1f at z = %s; 4.6 micrometres %.2f +/- %.2f times, %.0f days after the brightest Gaia visit"%(o["id"],b,G[i],10**(.4*(b-G[i])),G[i]-DM,o["z"],w[k]/q,e[k]/q,m[k]-t[i]))
