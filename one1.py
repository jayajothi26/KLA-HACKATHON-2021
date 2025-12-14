import math
diameter=240
n=6
degree=0
radius=diameter/2
step=(2*radius)/(n-1)
theta=math.radians(degree)
points=[]
for i in range(0,n):
    t=-radius+i*step
    x=t*math.cos(theta)
    y=t*math.sin(theta)
    points.append((x,y))
with open('output1.txt','w') as f:
    for x,y in points:
        f.write(f"({x:.4f},{y:.4f})"+"\n")