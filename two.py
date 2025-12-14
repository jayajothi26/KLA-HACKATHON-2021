diameter=int(input("enter the diameter:"))
die_size_x,die_size_y=map(int,input("enter the die size:").split())
die_shift_x,die_shit_y=map(int,input("enter the die shift vector(x y):").split())
Cx,Cy=map(float,input("enter the distance of reference die center from COW(Cx Cy)").split())
radius=diameter/2
limit=int(radius/min(die_size_x,die_size_y))
def is_valid_die(x_llc,y_llc):
    corners=[(x_llc,y_llc),(x_llc+die_size_x,y_llc),(x_llc,y_llc+die_size_y),(x_llc+die_size_x,y_llc+die_size_y)]
    for x,y in corners:
        if x*x+y*y<=radius*radius:
            return True 
    return False
a=[]
for i in range(-limit,limit+1):
    for j in range(-limit,limit+1):
        cx,cy=Cx+i*die_size_x,Cy+j*die_size_y
        x_llc,y_llc=cx-die_size_x/2,cy-die_size_y/2
        if is_valid_die(x_llc,y_llc):
            a.append((i,j,x_llc,y_llc))
with open('output_milestone2.txt','w') as f:
    for i,j,x,y in a:
        f.write(f"({i},{j}):({x:.4f},{y:.4f})"+'\n')