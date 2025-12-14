import math

# -------------------------------------------------
# INPUTS
# -------------------------------------------------

# Wafer
wafer_diameter = 200
wafer_radius = wafer_diameter / 2

# Edge exclusion
edge_exclusion = 5

# Die size
die_size_x = 10
die_size_y = 8

# Streets
die_street_x = 2
die_street_y = 2
ret_street_x = 5
ret_street_y = 5

# Reticle
rows = 2
cols = 3

# Reference die center
ref_x = 0
ref_y = 0

# Die shift
sx = 0
sy = 0

# Gripper
gripper_angles = [45, 135, 225, 315]   # degrees
gripper_width = 20
gripper_height = 20

# Measurement points from Milestone 4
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
def angle_of_point(x,y):
    angle=math.degrees(math.atan2(y,x))
    return angle if angle>=0 else angle+360
def inside_gripper_angle(x,y):
    ang=angle_of_point(x,y)
    for g in gripper_angles:
        if abs(ang-g)<=5:
            return True
    return False
def inside_gripper_rectangle(x,y):
    return (-gripper_width/2<=x<=gripper_width/2 and -gripper_height/2<=y<=gripper_height/2)
def index_function(x,y):
    die_pitch_x=die_size_x+die_street_x
    die_pitch_y=die_size_y+die_street_y
    col=round((x-ref_x-sx)/die_pitch_x)
    row=round((y-ref_y-sy)/die_pitch_y)
    return int(row),int(col)
valid_outputs=[]
for x,y in measurement_points:
    if not inside_wafer(x,y):
        continue 
    if not outside_edge_exclusion(x,y):
        continue
    if inside_gripper_angle(x,y):
        continue
    if inside_gripper_rectangle(x,y):
        continue 
    d_row,d_col=index_function(x,y)
    valid_outputs.append((d_row,d_col,x,y))
with open('output_M5.txt','w') as f:
    for r,c,x,y in valid_outputs:
        f.write(f"({r},{c}):({x:.4f},{y:.4f})"+'\n')