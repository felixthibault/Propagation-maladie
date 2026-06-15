import random, math, matplotlib.pyplot as plt
Taille_graphique = 100
Temps_contagion = 7
Puissance_maladie = 8
Densite_population = 5
facteur_distance = Puissance_maladie/Densite_population


#Position d'un point
class Position:
    # x: float
    # y: float
    def __init__(self, x, y):
        self.x=x
        self.y=y
    def pos(self):
        return (self.x, self.y)

#Structure d'une personne
class Personne:
    # position: Position
    # malade: bool
    # stage: int
    def __init__(self, position, stage):
        self.position = position
        self.malade = False if stage == 0 else True
        self.stage = stage
    def is_sick(self):
        return self.malade

def random_personne(stage):
    x=random.randrange(-Taille_graphique,Taille_graphique)
    y=random.randrange(-Taille_graphique,Taille_graphique)
    return Personne(Position(x,y), stage)

def population_uniforme():
    liste_population=list()
    for i in range (-Taille_graphique, Taille_graphique, Densite_population):
        for j in range (-Taille_graphique, Taille_graphique, Densite_population):
            if i==j==0:
                liste_population.append(Personne(Position(0,0), Temps_contagion))
            else:
                liste_population.append(Personne(Position(i,j), 0))  #Personne saine à une distribution uniforme
        #On obtient une population uniforme et très dense
    return liste_population

def population_aleatoire():
    liste_population=[]
    for i in range (1,Taille_graphique):
        liste_population.append(random_personne(0)) #Personne saine de stage 0 à une position aléatoire
    liste_population.append(Personne(Position(0,0), Temps_contagion)) #Personne malade centrée à l'origine à un stage maximal
    return liste_population

def distance_personnes(personne1,personne2):
    (x1,y1)=personne1.position.pos()
    (x2,y2)=personne2.position.pos()
    return math.sqrt((x1-x2)**2+(y1-y2)**2)

def generer_probabilite(population):
    matrice_distances=[]
    for person1 in population:
        for person2 in population:
            matrice_distances.append(distance_personnes(person1,person2))
        #On obtient une matrice des distances entre personnes qu'on suppose immobiles
    matrice_prob= []
    for i in range (0,len(matrice_distances)):
        index=matrice_distances[i]
        if index==0 or index >=Puissance_maladie: #Distance maximale où la contagion est possible
            matrice_prob.append(0)
        else: matrice_prob.append(facteur_distance/index) #Selon la probabilité de contagion selon la distance, il y a une probabilité d'être contaminé
    return matrice_prob

def generer_contagion(population):
    matrice_contagion=[]
    for person1 in population:
        for person2 in population:
            malade1=person1.is_sick()
            malade2=person2.is_sick()

            if malade1==malade2:
                matrice_contagion.append(0) #Si les deux personnes sont dans le même état, inutile d'aller plus loin
            elif malade1==False and malade1!=malade2:
                matrice_contagion.append(1) #Si la personne 2 est malade, mais pas la personne 1, la personne 1 peut être contaminée
            else: matrice_contagion.append(0) #La personne 1 est déjà contaminée, inutile d'aller plus loin
                
    return matrice_contagion

def multiplication_matrice_etats(matrice_prob, matrice_contagion, taille_population):
    liste_personne_a_risque=[0]*taille_population

    for index in range(0, len(matrice_prob)): #Itérer dans la matrice représentant la probabilité de contagion selon la distance entre individus
        #Itérer dans la matrice représentant la possibilité de contagion selon l'état des individus par rapport à personne 1
        ligne = index // taille_population
        liste_personne_a_risque[ligne]+= (matrice_prob[index]*matrice_contagion[index])
        #On additionne toutes les valeurs d'une ligne de matrice en sachant la taille de la population en même temps qu'on multiplie tous les index des deux matrices
    return liste_personne_a_risque

def extraire_points(population):
    liste_malade_x=[]
    liste_malade_y=[]
    liste_sain_x=[]
    liste_sain_y=[]

    for personne in population:
        point=personne.position.pos()
        if personne.is_sick():
            liste_malade_x.append(point[0])
            liste_malade_y.append(point[1])
        else :
            liste_sain_x.append(point[0])
            liste_sain_y.append(point[1])
    return [liste_malade_x,liste_malade_y,liste_sain_x,liste_sain_y]

def contagion_aleatoire(probabilite):
    return random.random() > probabilite

def main():
    #setup

    # population=population_aleatoire()
    population=population_uniforme()
    taille_population=len(population)
    matrice_prob=generer_probabilite(population) #constant puisque les individus sont immobiles
    liste_double=extraire_points(population)
    plt.plot(liste_double[0], liste_double[1], 'ro', color="green")
    plt.plot(liste_double[2], liste_double[3], 'ro', color="red")
    plt.axis((-Taille_graphique-1, Taille_graphique, -Taille_graphique-1, Taille_graphique))
    plt.show()
    plt.close()

    #Récursion pour générer un graphique
    #La population est mise à jour: ceux qui peuvent tomber malade sont contaminés, ceux qui sont malades descendent d'un tick de temps, ceux qui ne sont plus malades se rétablissent.
    n=1
    update(n,population, matrice_prob, taille_population)

def update(n,population, matrice_prob, taille_population):
    #Générer la matrice de contagion possible
    matrice_contagion=generer_contagion(population)
    # print(matrice_contagion)
    #Trouver la liste de personne à risque de contagion selon les probabilités (distances) et la possibilité de contagion
    liste_personne_a_risque=multiplication_matrice_etats(matrice_prob, matrice_contagion, taille_population)
    # print(liste_personne_a_risque)
    #Mettre à jour la liste des malades
    for index in range(0, taille_population):
        if liste_personne_a_risque[index]>=1:
            population[index].malade=True
            population[index].stage=Temps_contagion
        elif liste_personne_a_risque[index]>0.2:
            if contagion_aleatoire(liste_personne_a_risque[index]):
                population[index].malade=True
        elif population[index].malade==True:
            population[index].stage-=1
            if population[index].stage==0:population[index].malade=False    
    liste_double=extraire_points(population)
    plt.plot(liste_double[0], liste_double[1], 'ro', color="green")
    plt.plot(liste_double[2], liste_double[3], 'ro', color="red")
    plt.axis((-Taille_graphique, Taille_graphique, -Taille_graphique, Taille_graphique))
    plt.show()
    plt.close()
    if n>=100:
        print("RecursionError: maximum recursion depth exceeded")
        exit
    #Nouvelle récursion
    update(n, population, matrice_prob, taille_population)

main()