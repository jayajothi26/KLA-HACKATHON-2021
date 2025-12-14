diameter=int(input("enter the diameter:"))
die_size_x,die_size_y=map(int,input("enter the die size:").split())
die_shift_x,die_shit_y=map(int,input("enter the die shift vector(x y):").split())
Cx,Cy=map(float,input("enter the distance of reference die center from COW(Cx Cy)").split())
LLC0_x=Cx-(die_size_x/2)
LLC0_y=Cy-(die_size_y/2)
radius=diameter/2
limit=int(radius//min(die_size_x,die_size_y))+3
def die_inside_wafer(x1,y1):
    corners=[(x1,y1),(x1+die_size_x,y),(x,y+die_size_y),(x+die_size_y,y+die_size_y)]
    for cx,cy in corners:
        if cx*cx+cy*cy<=radius*radius:
            return True
    return False
output=[]
for i in range(-limit,limit+1):
    for j in range(-limit,limit+1):
        x=LLC0_x+i*die_size_x 
        y=LLC0_y+j*die_size_y 
        if die_inside_wafer(x,y):
            output.append((i,j,x,y))
for i,j,x,y in output:
    print(f"({i},{j}):({x:.4f},{y:.4f})")