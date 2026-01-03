import pygame
import sys
from random import shuffle
from tkinter import Tk, Canvas, Label, Button
from queue import PriorityQueue

# Directions (x, y)
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# ---------- LANCEMENT DES DIFFICULTÉS ----------
def lab5x5(): lab(5)
def lab6x6(): lab(6)
def lab7x7(): lab(7)
def lab8x8(): lab(8)
def lab25x25(): lab(25)
def lab55x55(): lab(55)
def lab91x91(): lab(91)

# ---------- JEU PRINCIPAL ----------
def lab(m):
    global win
    win.destroy()

    pygame.init()

    if m < 10:
        TAILLE_CASE = 150
    elif m < 50:
        TAILLE_CASE = 30
    else:
        TAILLE_CASE = 10

    SCREEN_WIDTH = SCREEN_HEIGHT = TAILLE_CASE * m

    COULEUR_FOND = (255, 255, 255)
    COULEUR_MUR = (0, 0, 0)
    COULEUR_JOUEUR = (0, 0, 255)
    COULEUR_ENTREE = (0, 255, 0)
    COULEUR_SORTIE = (255, 0, 0)
    COULEUR_CHEMIN = (255, 255, 0)

    labyrinthe = generer_labyrinthe(m)

    entree = (0, 0)
    sortie = (m - 1, m - 1)
    labyrinthe[entree[1]][entree[0]] = 0
    labyrinthe[sortie[1]][sortie[0]] = 0

    position_joueur = [0, 0]

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(f"Labyrinthe {m}x{m}")

    font = pygame.font.Font(None, 23)
    screen.fill((0, 0, 0))
    instructions = [
        "Vous êtes enfermés dans un labyrinthe.",
        "Rejoignez la sortie rouge.",
        "Déplacements : Z Q S D",
        "Appuyez sur E pour afficher l'aide"
    ]
    for i, txt in enumerate(instructions):
        screen.blit(font.render(txt, True, (255, 255, 255)), (20, 50 + i * 30))
    pygame.display.flip()
    pygame.time.wait(4000)

    clock = pygame.time.Clock()
    chemin_aide = []
    aide_active = False
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        touches = pygame.key.get_pressed()
        x, y = position_joueur

        if touches[pygame.K_q] and x > 0 and labyrinthe[y][x - 1] == 0:
            position_joueur[0] -= 1
            aide_active = False
        if touches[pygame.K_d] and x < m - 1 and labyrinthe[y][x + 1] == 0:
            position_joueur[0] += 1
            aide_active = False
        if touches[pygame.K_z] and y > 0 and labyrinthe[y - 1][x] == 0:
            position_joueur[1] -= 1
            aide_active = False
        if touches[pygame.K_s] and y < m - 1 and labyrinthe[y + 1][x] == 0:
            position_joueur[1] += 1
            aide_active = False

        if touches[pygame.K_e] and not aide_active:
            chemin_aide = a_star(labyrinthe, tuple(position_joueur), sortie)
            aide_active = True

        screen.fill(COULEUR_FOND)

        for y in range(m):
            for x in range(m):
                if labyrinthe[y][x] == 1:
                    couleur = COULEUR_MUR
                elif (x, y) == entree:
                    couleur = COULEUR_ENTREE
                elif (x, y) == sortie:
                    couleur = COULEUR_SORTIE
                else:
                    couleur = COULEUR_FOND

                pygame.draw.rect(
                    screen, couleur,
                    (x * TAILLE_CASE, y * TAILLE_CASE, TAILLE_CASE, TAILLE_CASE)
                )

        for cx, cy in chemin_aide:
            pygame.draw.rect(
                screen, COULEUR_CHEMIN,
                (cx * TAILLE_CASE, cy * TAILLE_CASE, TAILLE_CASE, TAILLE_CASE)
            )

        pygame.draw.rect(
            screen, COULEUR_JOUEUR,
            (position_joueur[0] * TAILLE_CASE, position_joueur[1] * TAILLE_CASE, TAILLE_CASE, TAILLE_CASE)
        )

        if tuple(position_joueur) == sortie:
            font = pygame.font.Font(None, 36)
            screen.fill((0, 0, 0))
            text = font.render("Félicitations !", True, (0, 255, 0))
            screen.blit(text, text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)))
            pygame.display.flip()
            pygame.time.wait(3000)
            running = False

        pygame.display.flip()
        clock.tick(10)

    pygame.quit()
    return


# ---------- GÉNÉRATION LABYRINTHE ----------
def generer_labyrinthe(taille):
    lab = [[1] * taille for _ in range(taille)]
    dfs(0, 0, lab)
    return lab

def dfs(x, y, lab):
    lab[y][x] = 0
    directions = DIRECTIONS[:]
    shuffle(directions)

    for dx, dy in directions:
        nx, ny = x + dx * 2, y + dy * 2
        if 0 <= nx < len(lab)-1 and 0 <= ny < len(lab)-1 and lab[ny][nx] == 1:
            lab[y + dy][x + dx] = 0
            dfs(nx, ny, lab)

# ---------- A* ----------
def a_star(lab, start, goal):
    open_set = PriorityQueue()
    open_set.put((0, start))
    came_from = {}
    g_score = {start: 0}

    while not open_set.empty():
        current = open_set.get()[1]
        if current == goal:
            return reconstruct_path(came_from, current)[1:]

        for dx, dy in DIRECTIONS:
            neighbor = (current[0] + dx, current[1] + dy)
            if 0 <= neighbor[0] < len(lab[0]) and 0 <= neighbor[1] < len(lab):
                if lab[neighbor[1]][neighbor[0]] == 0:
                    tentative = g_score[current] + 1
                    if neighbor not in g_score or tentative < g_score[neighbor]:
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative
                        f = tentative + heuristic(neighbor, goal)
                        open_set.put((f, neighbor))
    return []

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def reconstruct_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    return path[::-1]

# ---------- MENU TKINTER ----------
win = Tk()
win.title("Choix de difficulté")
win.geometry("1000x800")

zg = Canvas(win, bg='blue', width=996, height=796)
zg.grid()

Label(zg, text="Jeu du Labyrinthe", font=("Arial", 40), bg='blue').place(x=260, y=100)
Label(zg, text="Choisissez la difficulté", font=("Arial", 25), bg='blue').place(x=300, y=200)

Button(zg, text="5x5", command=lab5x5, font=("Arial", 20)).place(x=450, y=300)
Button(zg, text="6x6", command=lab6x6, font=("Arial", 20)).place(x=450, y=350)
Button(zg, text="7x7", command=lab7x7, font=("Arial", 20)).place(x=450, y=400)
Button(zg, text="8x8", command=lab8x8, font=("Arial", 20)).place(x=450, y=450)
Button(zg, text="25x25", command=lab25x25, font=("Arial", 20)).place(x=450, y=500)
Button(zg, text="55x55", command=lab55x55, font=("Arial", 20)).place(x=450, y=550)
Button(zg, text="91x91", command=lab91x91, font=("Arial", 20)).place(x=450, y=600)

win.mainloop()

