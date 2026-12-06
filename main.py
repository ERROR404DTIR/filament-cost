#!/usr/bin/env python3
import argparse,math
D={"PLA":1.24,"PETG":1.27,"ABS":1.04,"TPU":1.20,"ASA":1.07}
p=argparse.ArgumentParser(description="Filament mass and cost estimator");p.add_argument("--length-m",type=float,required=True);p.add_argument("--diameter",type=float,choices=[1.75,2.85],default=1.75);p.add_argument("--material",choices=D,default="PLA");p.add_argument("--spool-g",type=float,default=1000);p.add_argument("--price",type=float,default=20);p.add_argument("--waste",type=float,default=5);a=p.parse_args()
if min(a.length_m,a.diameter,a.spool_g,a.price)<=0 or a.waste<0:p.error("Values must be positive and waste non-negative")
mass=math.pi*(a.diameter/2)**2*(a.length_m*1000)/1000*D[a.material]*(1+a.waste/100)
print(f"Mass: {mass:.1f} g\\nSpool share: {mass/a.spool_g*100:.1f}%\\nEstimated cost: {mass/a.spool_g*a.price:.2f}")
