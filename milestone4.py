import math
def inside_radius(x,y):
    return x*x+y*y<=measure_radius*measure_radius
def intersect_function(x,y):
    corners=[(x-die_size_x/2,y-die_size_y/2),(x-die_size_x/2,y+die_size_y/2),
             (x+die_size_x/2,y-die_size_y/2),(x+die_size_x/2,y+die_size_y/2)]
    if any(inside_radius(x,y) for x,y in corners):
        return True 
    return False
# -----------------------------
# INPUTS
# -----------------------------

# Wafer
wafer_diameter = 200
wafer_radius = wafer_diameter / 2

# Die size
die_size_x = 10
die_size_y = 8

# Die streets
die_street_x = 2
die_street_y = 2

# Reticle
rows = 2
cols = 3
ret_street_x = 5
ret_street_y = 5

# Reference die center from wafer center
ref_x = 0
ref_y = 0

# Die shift vector
sx = 0
sy = 0

# Measurement radius
measure_radius = 50

# Measurement points INSIDE a die (relative to die center)
measurement_points = [
    (2, 2),
    (-2, 2),
    (2, -2),
    (-2, -2)
]
output=[]
reticle_width=cols*die_size_x+(cols-1)*die_street_x
reticle_height=rows*die_size_y+(rows-1)*die_street_y
limit=int(wafer_radius/min(reticle_width,reticle_height))+2
for R in range(-limit,limit+1):
    for C in range(-limit,limit+1):
        ret_x=C*(reticle_width+ret_street_x)
        ret_y=R*(reticle_height+ret_street_y)
        for i in range(0,rows):
            for j in range(0,cols):
                die_x=j*(die_size_x+die_street_x)
                die_y=i*(die_size_y+die_street_y)
                cx=ref_x+ret_x+sx+die_x
                cy=ref_y+sy+ret_y+die_y
                if not intersect_function(cx,cy):
                    continue
                for x,y in measurement_points:
                    dx=x+cx
                    dy=y+cy
                    if inside_radius(dx,dy):
                        die_row=R*rows+i
                        die_col=C*cols+j 
                        output.append((die_row,die_col,dx,dy))
with open('output_M4.txt','w') as f:
    for i,j,x,y in output:
        f.write(f"({i},{j}):({x},{y})"+'\n')