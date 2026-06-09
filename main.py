
from services.scramble import get_scramble, gen_new_cube, print_scramble, show_cube
from services.moves import gen_scramble


# new cube
cube = gen_new_cube()
show_cube(cube)


# Get a scramble and print it
scramble = get_scramble()
print_scramble(scramble)


# scramble the cube and show the faces
scrambled_cube = gen_scramble(cube, scramble)
show_cube(scrambled_cube)
