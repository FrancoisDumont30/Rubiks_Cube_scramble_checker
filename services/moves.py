"""
Rotations
"""

# "Front cube" move
def move_front1(cube) :
    copy = cube
    cube[2], cube[5], cube[8], cube[1], cube[4], cube[7], cube[0], cube[3], cube[6] = [copy[i] for i in range(9)]

def move_front2(cube) :
    copy = cube
    cube[8], cube[7], cube[6], cube[5], cube[4], cube[3], cube[2], cube[1], cube[0] = [copy[i] for i in range(9)]

def move_frontR(cube) :
    copy = cube
    cube[6], cube[3], cube[0], cube[7], cube[4], cube[1], cube[8], cube[5], cube[2] = [copy[i] for i in range(9)]

# "Side cube" move
# Turn 1x clockwise -----------------------------------------------------------------------------------------------------------
def turn1(cube, face):
  
    if face == "F" :
        move_side = [cube[3][8], cube[3][5], cube[3][2], cube[4][6], cube[4][7], cube[4][8], cube[1][0], cube[1][3], cube[1][6], cube[5][2], cube[5][1], cube[5][0]]
        cube[4][6], cube[4][7], cube[4][8], cube[1][0], cube[1][3], cube[1][6], cube[5][2], cube[5][1], cube[5][0], cube[3][8], cube[3][5], cube[3][2] = [move_side[i] for i in range(12)]
        list = cube[0]
        move_front1(list)


    elif face == "R" :
        move_side = [cube[0][8], cube[0][5], cube[0][2], cube[4][8], cube[4][5], cube[4][2], cube[2][0], cube[2][3], cube[2][6], cube[5][8], cube[5][5], cube[5][2]]
        cube[4][8], cube[4][5], cube[4][2], cube[2][0], cube[2][3], cube[2][6], cube[5][8], cube[5][5], cube[5][2], cube[0][8], cube[0][5], cube[0][2] = [move_side[i] for i in range(12)]
        list = cube[1]
        move_front1(list)
        
    elif face == "B" :
        move_side = [cube[1][8], cube[1][5], cube[1][2], cube[4][2], cube[4][1], cube[4][0], cube[3][0], cube[3][3], cube[3][6], cube[5][6], cube[5][7], cube[5][8]]
        cube[4][2], cube[4][1], cube[4][0], cube[3][0], cube[3][3], cube[3][6], cube[5][6], cube[5][7], cube[5][8], cube[1][8], cube[1][5], cube[1][2] = [move_side[i] for i in range(12)]
        list = cube[2]
        move_front1(list)

    elif face == "L" :
        move_side = [cube[2][8], cube[2][5], cube[2][2], cube[4][0], cube[4][3], cube[4][6], cube[0][0], cube[0][3], cube[0][6], cube[5][0], cube[5][3], cube[5][6]]
        cube[4][0], cube[4][3], cube[4][6], cube[0][0], cube[0][3], cube[0][6], cube[5][0], cube[5][3], cube[5][6], cube[2][8], cube[2][5], cube[2][2] = [move_side[i] for i in range(12)]
        list = cube[3]
        move_front1(list)

    elif face == "U" :
        move_side = [cube[3][2], cube[3][1], cube[3][0], cube[2][2], cube[2][1], cube[2][0], cube[1][2], cube[1][1], cube[1][0], cube[0][2], cube[0][1], cube[0][0]]
        cube[2][2], cube[2][1], cube[2][0], cube[1][2], cube[1][1], cube[1][0], cube[0][2], cube[0][1], cube[0][0], cube[3][2], cube[3][1], cube[3][0] = [move_side[i] for i in range(12)]
        list = cube[4]
        move_front1(list)

    elif face == "D" :
        move_side = [cube[3][6], cube[3][7], cube[3][8], cube[0][6], cube[0][7], cube[0][8], cube[1][6], cube[1][7], cube[1][8], cube[2][6], cube[2][7], cube[2][8]]
        cube[0][6], cube[0][7], cube[0][8], cube[1][6], cube[1][7], cube[1][8], cube[2][6], cube[2][7], cube[2][8], cube[3][6], cube[3][7], cube[3][8] = [move_side[i] for i in range(12)]
        list = cube[5]
        move_front1(list)

# Turn 2x ---------------------------------------------------------------------------------------------------------------------
def turn2(cube, face):
  
    if face == "F" :
        move_side = [cube[3][8], cube[3][5], cube[3][2], cube[4][6], cube[4][7], cube[4][8], cube[1][0], cube[1][3], cube[1][6], cube[5][2], cube[5][1], cube[5][0]]
        cube[1][0], cube[1][3], cube[1][6], cube[5][2], cube[5][1], cube[5][0], cube[3][8], cube[3][5], cube[3][2], cube[4][6], cube[4][7], cube[4][8] = [move_side[i] for i in range(12)]
        list = cube[0]
        move_front2(list)

    elif face == "R" :
        move_side = [cube[0][8], cube[0][5], cube[0][2], cube[4][8], cube[4][5], cube[4][2], cube[2][0], cube[2][3], cube[2][6], cube[5][8], cube[5][5], cube[5][2]]
        cube[2][0], cube[2][3], cube[2][6], cube[5][8], cube[5][5], cube[5][2], cube[0][8], cube[0][5], cube[0][2], cube[4][8], cube[4][5], cube[4][2] = [move_side[i] for i in range(12)]
        list = cube[1]
        move_front2(list)
        
    elif face == "B" :
        move_side = [cube[1][8], cube[1][5], cube[1][2], cube[4][2], cube[4][1], cube[4][0], cube[3][0], cube[3][3], cube[3][6], cube[5][6], cube[5][7], cube[5][8]]
        cube[3][0], cube[3][3], cube[3][6], cube[5][6], cube[5][7], cube[5][8], cube[1][8], cube[1][5], cube[1][2],  cube[4][2], cube[4][1], cube[4][0]  = [move_side[i] for i in range(12)]
        list = cube[2]
        move_front2(list)

    elif face == "L" :
        move_side = [cube[2][8], cube[2][5], cube[2][2], cube[4][0], cube[4][3], cube[4][6], cube[0][0], cube[0][3], cube[0][6], cube[5][0], cube[5][3], cube[5][6]]
        cube[0][0], cube[0][3], cube[0][6], cube[5][0], cube[5][3], cube[5][6], cube[2][8], cube[2][5], cube[2][2], cube[4][0], cube[4][3], cube[4][6] = [move_side[i] for i in range(12)]
        list = cube[3]
        move_front2(list)

    elif face == "U" :
        move_side = [cube[3][2], cube[3][1], cube[3][0], cube[2][2], cube[2][1], cube[2][0], cube[1][2], cube[1][1], cube[1][0], cube[0][2], cube[0][1], cube[0][0]]
        cube[1][2], cube[1][1], cube[1][0], cube[0][2], cube[0][1], cube[0][0], cube[3][2], cube[3][1], cube[3][0], cube[2][2], cube[2][1], cube[2][0] = [move_side[i] for i in range(12)]
        list = cube[4]
        move_front2(list)

    elif face == "D" :
        move_side = [cube[3][6], cube[3][7], cube[3][8], cube[0][6], cube[0][7], cube[0][8], cube[1][6], cube[1][7], cube[1][8], cube[2][6], cube[2][7], cube[2][8]]
        cube[1][6], cube[1][7], cube[1][8], cube[2][6], cube[2][7], cube[2][8], cube[3][6], cube[3][7], cube[3][8], cube[0][6], cube[0][7], cube[0][8] = [move_side[i] for i in range(12)]
        list = cube[5]
        move_front2(list)

# Turn R : turn anti - clockwise----------------------------------------------------------------------------------------------
def turnR(cube, face):
  
    if face == "F" :
        move_side = [cube[3][8], cube[3][5], cube[3][2], cube[4][6], cube[4][7], cube[4][8], cube[1][0], cube[1][3], cube[1][6], cube[5][2], cube[5][1], cube[5][0]]
        cube[5][2], cube[5][1], cube[5][0], cube[3][8], cube[3][5], cube[3][2], cube[4][6], cube[4][7], cube[4][8], cube[1][0], cube[1][3], cube[1][6] = [move_side[i] for i in range(12)]
        list = cube[0]
        move_frontR(list)

    elif face == "R" :
        move_side = [cube[0][8], cube[0][5], cube[0][2], cube[4][8], cube[4][5], cube[4][2], cube[2][0], cube[2][3], cube[2][6], cube[5][8], cube[5][5], cube[5][2]]
        cube[5][8], cube[5][5], cube[5][2], cube[0][8], cube[0][5], cube[0][2], cube[4][8], cube[4][5], cube[4][2], cube[2][0], cube[2][3], cube[2][6] = [move_side[i] for i in range(12)]
        list = cube[1]
        move_frontR(list)
        
    elif face == "B" :
        move_side = [cube[1][8], cube[1][5], cube[1][2], cube[4][2], cube[4][1], cube[4][0], cube[3][0], cube[3][3], cube[3][6], cube[5][6], cube[5][7], cube[5][8]]
        cube[5][6], cube[5][7], cube[5][8], cube[1][8], cube[1][5], cube[1][2],  cube[4][2], cube[4][1], cube[4][0], cube[3][0], cube[3][3], cube[3][6] = [move_side[i] for i in range(12)]
        list = cube[2]
        move_frontR(list)

    elif face == "L" :
        move_side = [cube[2][8], cube[2][5], cube[2][2], cube[4][0], cube[4][3], cube[4][6], cube[0][0], cube[0][3], cube[0][6], cube[5][0], cube[5][3], cube[5][6]]
        cube[5][0], cube[5][3], cube[5][6], cube[2][8], cube[2][5], cube[2][2], cube[4][0], cube[4][3], cube[4][6], cube[0][0], cube[0][3], cube[0][6] = [move_side[i] for i in range(12)]
        list = cube[3]
        move_frontR(list)

    elif face == "U" :
        move_side = [cube[3][2], cube[3][1], cube[3][0], cube[2][2], cube[2][1], cube[2][0], cube[1][2], cube[1][1], cube[1][0], cube[0][2], cube[0][1], cube[0][0]]
        cube[0][2], cube[0][1], cube[0][0], cube[3][2], cube[3][1], cube[3][0], cube[2][2], cube[2][1], cube[2][0], cube[1][2], cube[1][1], cube[1][0] = [move_side[i] for i in range(12)]
        list = cube[4]
        move_frontR(list)

    elif face == "D" :
        move_side = [cube[3][6], cube[3][7], cube[3][8], cube[0][6], cube[0][7], cube[0][8], cube[1][6], cube[1][7], cube[1][8], cube[2][6], cube[2][7], cube[2][8]]
        cube[2][6], cube[2][7], cube[2][8], cube[3][6], cube[3][7], cube[3][8], cube[0][6], cube[0][7], cube[0][8], cube[1][6], cube[1][7], cube[1][8] = [move_side[i] for i in range(12)]
        list = cube[5]
        move_frontR(list)


# Apply the right turn to the cube-------------------------
def turn(cube, string):
    #cube = [f_green, f_red, f_blue, f_orange, f_white, f_yellow]
    get_cube = ["F", "R", "B", "L", "U", "D"]
    if len(string) == 1 :
        turn1(cube, string[0])

    else :
        j = string[1]
        if j == "'":
            turnR(cube, string[0])

        elif j == "2":
            turn2(cube, string[0]) 


# Apply the scramble to the cube---------------------------
def gen_scramble(cube, scramble):
    for ele in scramble:
        turn(cube, ele)
    return cube