def inside_wafer(x,y):
    return x*x+y*y<=radius*radius
with open('D:\KLA WORKSHOP-2K21\input.txt','r') as f:
    lines=f.read().splitlines()
diameter=float(lines[0].split('=')[1])
die_size_x,die_size_y=map(int,lines[1].split('=')[1].split(','))
sx,sy=map(int,lines[2].split('=')[1].split(','))
ref_x,ref_y=map(int,lines[3].split('=')[1].split(','))
rows, cols = map(int, lines[4].split("=")[1].split(","))
ret_street_x, ret_street_y = map(float, lines[5].split("=")[1].split(","))
die_street_x, die_street_y = map(float, lines[6].split("=")[1].split(","))
radius=diameter/2
reticle_width=cols*die_size_x+(cols-1)*die_street_x
reticle_height=rows*die_size_y+(rows-1)*die_street_y
limit=int(radius/min(die_size_x,die_size_y))+2
output=[]
for R in range(-limit,limit+1):
    for C in range(-limit,limit+1):
        ret_x=C*(reticle_width+ret_street_x)
        ret_y=R*(reticle_height+ret_street_y)
        for i in range(rows):
            for j in range(cols):
                off_x=j*(die_size_x+die_street_x)
                off_y=i*(die_size_y+die_street_y)
                cx=ref_x+sx+ret_x+off_x
                cy=ref_y+sy+ret_y+off_y
                corners=[(cx-die_size_x/2,cy-die_size_y/2),(cx+die_size_x/2,cy-die_size_y/2),
                         (cx-die_size_x/2,cy+die_size_y/2),(cx+die_size_x/2,cy+die_size_y/2)]
            if any(inside_wafer(x,y) for x,y in corners):
                llc_x=cx-die_size_x/2
                llc_y=cy-die_size_y/2
                output.append((R*rows+i,C*cols+j,llc_x,llc_y))
with open('output.txt','w') as f:
    for r,c,x,y in output:
        f.write(f"{str(r)},{str(c)},{str(x)},{str(y)}"+'\n')
