import math
wafer_diameter = 200
wafer_radius = wafer_diameter / 2
edge_exclusion = 5
die_size_x = 10
die_size_y = 8
die_street_x = 2
die_street_y = 2
ret_street_x = 5
ret_street_y = 5
rows = 2
cols = 3
ref_x = 0
ref_y = 0
sx = 0
sy = 0
gripper_angles = [45, 135, 225, 315]   
gripper_width = 20
gripper_height = 20
measurement_points = [
    (45.1232, 2.3243),
    (47.1232, -2.3243),
    (47.4512, -7.1234),
    (10, 10),
    (80, 0)
]
def inside_wafer(x,y):
    return x*x+y*y<=wafer_radius*wafer_radius
def outside_edge_exclusion(x,y):
    return x*x+y*y<=(wafer_radius-edge_exclusion)**2
def inside_gripper_angle(x,y):
    ang=math.degrees(math.atan2(y,x))
    if ang<0:
        ang+=360
    for g in gripper_angles:
        if abs(g-ang)<=5:
            return True
    return False
def inside_gripper_rectangle(x,y):
    return (-gripper_width/2<=x<=gripper_width/2) and (-gripper_height/2<=y<=gripper_height/2)
output=[]
for x,y in measurement_points:
    if not inside_wafer(x,y):
        continue
    if not outside_edge_exclusion(x,y):
        continue
    if inside_gripper_angle(x,y):
        continue
    if inside_gripper_rectangle(x,y):
        continue
    die_pitch_x=die_size_x+die_street_x
    die_pitch_y=die_size_y+die_street_y
    col=round((x-ref_x-sx)/die_pitch_x)
    row=round((y-ref_y-sy)/die_pitch_y)
    die_index_x,die_index_y=int(row),int(col)
    output.append((die_index_x,die_index_y,x,y))
with open('output5.txt','w') as f:
    for i,j,x,y in output:
        f.write(f"({i},{j}):({x},{y})"+'\n')
