import math
diameter=300
n=10
angle=30 
radius=diameter/2 
radians=math.radians(angle) 
step=radius/(n-1) 
points=[]
for i in range(n):
    d=i*step 
    x=d*math.cos(radians)
    y=d*math.sin(radians)
    points.append((round(x,4),round(y,4)))
print(points)