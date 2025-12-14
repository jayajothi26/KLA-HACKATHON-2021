def inside_radius(x,y):
    if x*x+y*y<=measure_radius*measure_radius:
            return True
    return False
def is_valid_die(llc_x,llc_y):
    corners=[(llc_x,llc_y),(llc_x+die_size_x,llc_y),(llc_x,llc_y+die_size_y),(llc_x+die_size_x,llc_y+die_size_y)]
    for x,y in corners:
        if inside_radius(x,y):
            return True
    return False
with open('D:\KLA WORKSHOP-2K21\input.txt','r') as f:
    lines=f.read().splitlines()
diameter=float(lines[0].split('=')[1])
die_size_x,die_size_y=map(int,lines[1].split('=')[1].split(','))
sx,sy=map(int,lines[2].split('=')[1].split(','))
ref_x,ref_y=map(int,lines[3].split('=')[1].split(','))
rows, cols = map(int, lines[4].split("=")[1].split(","))
ret_street_x, ret_street_y = map(float, lines[5].split("=")[1].split(","))
die_street_x, die_street_y = map(float, lines[6].split("=")[1].split(","))
measure_radius = 50

# Measurement points INSIDE a die (relative to die center)
measurement_points = [
    (2, 2),
    (-2, 2),
    (2, -2),
    (-2, -2)
]
radius=diameter/2
reticle_width=cols*die_size_x+(cols-1)*die_street_x
reticle_height=rows*die_size_x+(rows-1)*die_street_y
limit=int(radius/min(die_size_x,die_size_y))
output=[]
for R in range(-limit,limit+1):
    for C in range(-limit,limit+1):
        ret_x=C*(reticle_width+ret_street_x)
        ret_y=R*(reticle_height+ret_street_y)
        for i in range(0,rows):
            for j in range(0,cols):
                die_x=j*(die_size_x+die_street_x)
                die_y=i*(die_size_y+die_street_y)
                cx=ref_x+ret_x+sx+die_x
                cy=ref_y+ret_y+sy+die_y
                llc_x=cx-die_size_x/2
                llc_y=cy-die_size_y/2
                if not is_valid_die(llc_x,llc_y):
                    continue
                for x,y in measurement_points:
                    dx=x+cx
                    dy=y+cy
                    if inside_radius(dx,dy):
                        die_x_index=R*rows+i
                        die_y_index=C*cols+j
                        output.append((die_x_index,die_y_index,dx,dy))

with open('output4.txt','w') as f:
    for i,j,x,y in output:
        f.write(f"({i},{j}):({x},{y})"+'\n')
