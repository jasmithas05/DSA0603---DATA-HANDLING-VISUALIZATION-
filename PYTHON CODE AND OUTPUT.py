# DSA06 Assignment 1 – reproducible practical work
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.colors import TwoSlopeNorm
import seaborn as sns

markets=[f"M{i}" for i in range(1,11)]
crop=["Vegetables","Fruits","Cereals","Pulses","Spices","Flowers","Vegetables","Spices","Fruits","Cereals"]
arrivals=np.array([52000,18500,7400,2600,950,410,120,45,3200,0])
price=np.array([1850,3400,2300,6800,12500,9600,2100,15800,4100,2250])
grade=["B","A","A","B","A","C","C","B","B","C"]
df=pd.DataFrame({"Market":markets,"Crop group":crop,"Arrivals":arrivals,"Price":price,"Grade":grade})
crop_colors={"Vegetables":"#0072B2","Fruits":"#E69F00","Cereals":"#009E73","Pulses":"#CC79A7","Spices":"#56B4E9","Flowers":"#D55E00"}
grade_markers={"A":"o","B":"s","C":"^"}

# Task 2/3: five-variable scatter/bubble chart; symlog retains the zero value.
fig,ax=plt.subplots(figsize=(8,4.5))
for _,r in df.iterrows():
    ax.scatter(r.Price,r.Arrivals,s=max(25,r.Arrivals/52000*650),
               c=crop_colors[r["Crop group"]],marker=grade_markers[r.Grade],edgecolor="black")
    ax.annotate(r.Market,(r.Price,r.Arrivals),xytext=(4,4),textcoords="offset points")
ax.set_yscale("symlog",linthresh=100)
ax.set(xlabel="Modal price (Rs/quintal)",ylabel="Arrivals (tonnes)",title="Market overview")
plt.tight_layout(); plt.show()

# Task 3: scale calculations
for market,value in {"M1":1850,"M5":12500,"M8":15800}.items():
    print(market, "position cm =",15*value/16000)
print("Price read at 9 cm =",16000*9/15)
for market,value in {"M4":2600,"M5":950,"M7":120}.items():
    print(market, "area-proportional radius cm =",np.sqrt(value/52000))
print("M4 radius-proportional error factor =",1/(2600/52000))

# Task 4: tomato prices
tom24=np.array([22,35,18,41,27,15,30,24])
tom25=np.array([28,31,26,44,25,21,39,24])
fig,ax=plt.subplots(figsize=(5,5))
ax.scatter(tom24,tom25)
for i,(x,y) in enumerate(zip(tom24,tom25)): ax.annotate(f"K{i+1}",(x,y))
ax.plot([10,50],[10,50],"--",color="gray")
ax.set(xlim=(10,50),ylim=(10,50),xlabel="2024 Rs/kg",ylabel="2025 Rs/kg")
ax.set_aspect("equal"); plt.tight_layout(); plt.show()
print("Tomato percent changes:",np.round((tom25-tom24)/tom24*100,2))

# Task 5: logarithmic arrivals (zero is separately reported)
positive=df[df.Arrivals>0]
fig,ax=plt.subplots(figsize=(8,3.5))
ax.scatter(positive.Arrivals,np.ones(len(positive)))
for _,r in positive.iterrows(): ax.annotate(r.Market,(r.Arrivals,1))
ax.set_xscale("log"); ax.set_xlim(10,100000)
ax.set_xticks([10,100,1000,10000,100000])
ax.set_yticks([]); ax.set_xlabel("Arrivals (tonnes, log scale)")
plt.tight_layout(); plt.show()
print("M10 arrivals = 0; log position undefined.")
print("Log positions:",{m:12*(np.log10(v)-1)/4 for m,v in zip(markets,arrivals) if v>0})

# Task 6: rainfall polar chart and wind rose
months=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
rain=np.array([25,10,15,40,60,50,70,110,120,280,350,140])
theta=np.deg2rad(np.arange(12)*30+15)
fig=plt.figure(figsize=(5.5,5.5)); ax=fig.add_subplot(111,projection="polar")
ax.set_theta_zero_location("N"); ax.set_theta_direction(-1)
ax.bar(theta,rain/350*6,width=np.deg2rad(27),edgecolor="white")
ax.set_xticks(theta,months); ax.set_title("Rainfall cycle"); plt.tight_layout(); plt.show()
wind=np.array([8,22,18,9,6,12,15,10]); directions=["N","NE","E","SE","S","SW","W","NW"]
fig=plt.figure(figsize=(5,5)); ax=fig.add_subplot(111,projection="polar")
ax.set_theta_zero_location("N"); ax.set_theta_direction(-1)
ax.bar(np.deg2rad(np.arange(8)*45),wind,width=np.deg2rad(38))
ax.set_xticks(np.deg2rad(np.arange(8)*45),directions); ax.set_title("Wind rose"); plt.tight_layout(); plt.show()
print("October polar tip (cm):",4.8*np.sin(np.deg2rad(285)),4.8*np.cos(np.deg2rad(285)))
print("November/August area ratio:",(350/110)**2)

# Task 8: diverging district chart
districts=["Chennai","Coimbatore","Madurai","Salem","Tiruchirappalli","Tirunelveli","Vellore","Erode","Thanjavur","Dindigul"]
change=np.array([12.4,-6.8,3.1,-18,7.5,-2.2,25,-11.6,.4,16.9])
fig,ax=plt.subplots(figsize=(8,4))
sc=ax.scatter(change,np.arange(10),c=change,cmap="RdBu_r",
              norm=TwoSlopeNorm(vmin=-25,vcenter=0,vmax=25),s=85,edgecolor="black")
ax.axvline(0,color="black"); ax.set_yticks(np.arange(10),districts); ax.invert_yaxis()
ax.set_xlabel("Price change (%)"); plt.colorbar(sc,ax=ax); plt.tight_layout(); plt.show()
print("Normalised positions:",(change+25)/50)

# Task 9: single accent highlight
fig,ax=plt.subplots(figsize=(8,4))
ax.bar(markets,price,color=["#D55E00" if m=="M5" else "#BBBBBB" for m in markets])
ax.set_ylabel("Modal price (Rs/quintal)"); ax.set_title("M5 highlighted")
plt.tight_layout(); plt.show()

# Task 11: sorted dot plot
order=np.argsort(change)
fig,ax=plt.subplots(figsize=(8,4.5))
ax.hlines(np.arange(10),0,change[order],color="#BBBBBB")
ax.scatter(change[order],np.arange(10),c=np.where(change[order]>=0,"#0072B2","#D55E00"))
ax.axvline(0,color="black"); ax.set_yticks(np.arange(10),np.array(districts)[order])
ax.set_xlabel("Price change (%)"); plt.tight_layout(); plt.show()
