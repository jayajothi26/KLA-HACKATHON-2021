import math 
diameter=300
n=10
angle=30
theta=math.radians(angle)
radius=diameter/2 
steps=(radius*2)/(n-1)
points=[]
dx=math.cos(theta)
dy=math.sin(theta)
#points that lie on the line
for i in range(n):
    t=-radius+i*steps
    x=dx*t
    y=dy*t
    points.append((round(x,4),round(y,4)))
with open('output.txt','w') as f:
    for x,y in points:
        f.write(f"({x},{y})"+'\n')