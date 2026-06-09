import random as rd

"""
generate a scramble and have printed version

"""

# Géréré un cube résolu :
def gen_new_cube():
    cube = []
    for i in range(6) : # dizaine
        side = []
        for j in range(9) : # unité
            calcul = (i*10) + j
            side.append(calcul)
        cube.append(side)
    return cube

# Generate a 15 moves scramble list -----------------------
def get_scramble():
    side = ["F", "R", "L", "U", "B", "D"]
    sense = ["", "'", "2"]
    
    scramble = []
    last_side = ""

    for _ in range(15):
        new_side = rd.choice(side)
        while new_side == last_side:  
            new_side = rd.choice(side)
        scramble.append(new_side + rd.choice(sense))

        last_side = new_side  

    return scramble

# Show the scramble = print the list of scramble----------------------------------------
def print_scramble(scramble):
    print("Scramble :")
    print("  ".join(scramble)) 


def get_scramble_txt(scramble):
    scramble_txt = ''
    for ele in scramble :
        scramble_txt += ele +'  '

    return scramble_txt
    



# Print the cube-------------------------------------------
def show_cube(cube):
    print(f"\n\n\t\t\t\t -- White  --")
    print(f"\t\t\t\t {cube[4][0:3]}")
    print(f"\t\t\t\t {cube[4][3:6]}")
    print(f"\t\t\t\t {cube[4][6:9]}")

    print(f"\n\t -- Orange -- \t\t - Green -\t\t --- Red --- \t\t --- Blue ---")
    print(f"\t {cube[3][0:3]} \t\t {cube[0][0:3]}\t\t {cube[1][0:3]}\t\t {cube[2][0:3]}")
    print(f"\t {cube[3][3:6]}\t\t {cube[0][3:6]}\t\t {cube[1][3:6]}\t\t {cube[2][3:6]}")
    print(f"\t {cube[3][6:9]}\t\t {cube[0][6:9]}\t\t {cube[1][6:9]}\t\t {cube[2][6:9]}")

    print(f"\n\t\t\t\t -- Yellow --")
    print(f"\t\t\t\t {cube[5][0:3]}")
    print(f"\t\t\t\t {cube[5][3:6]}")
    print(f"\t\t\t\t {cube[5][6:9]}\n\n")


# Automated : scramble, show, generate and print it (and show the cube list)
# def auto_scramble() :
#     cube = gen_new_cube() 
#     scramble = get_scramble()
#     print_scramble(scramble) 
#     gen_scramble(cube, scramble) 
#     show_cube(cube)





#TEST ------------------------------------
# auto_scramble()

# print()
# for ele in cube :
#     print(ele)
