# Affichage d'un mélange de (Rubiks)Cube
  
## Intro  
Dans les concours officielles, les mélanges sont composés de 15 rotations représentées par la première lettre de la face à tourner : Front, Up, Back, Down, Right and Left.  
Chaque face est tournée d'un quart de tour dans le sens horaire. (horaire en regardant la face)  

Si la lettre est suivie de 2, on tourne 2 fois la face (180°)  
Si la lettre est suivie de ', on tourne dans le sens inverse.  
  
Le mélange est effectué face verte devant, blanche en haut.  

Cet outil est destiné à vérifier si le mélange est bien effectué.  


## Cube de départ  
  
Pour pouvoir vérifier le mélange, il faut que le cube soit résolu.  

J'ai utilisé un code couleur pour repérer les pièces du cube.  

Le chiffre des dizaines, donne la couleur de la pièce  
0 : vert  
1 : rouge  
2 : Bleu   
3 : Orange    
4 : Blanc  
5 : Jaune  

Le chiffre des unités indique la position de la pièce résolue sur la face.   
Ce chiffre est également l'index de la liste python.  

le 1 indique le coin haut à gauche  
le 4 indique le centre des faces (il ne bouge pas, le 4 sera toujours sur sa couleur)  
le 8 indique le coin bas à droite  

Voici le cube résolu dans mon application :  
![Cube résolu](services/images/start.png)


## Le mélange  

![Cube mélangé](services/images/scramble.png)  

## Vérification  

J'ai réalisé ce mélange sur un cube maison sur lequel j'ai numéroté les faces de la même façon.  
On peut appercevoir que les 3 faces affichées ont les numéros à la même position  

![Cube réel](services/images/cube.png)  