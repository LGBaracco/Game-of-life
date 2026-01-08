""" Assignment: life
Created on 06 dic. 2020
@author: L.G.Baracco """

from ipy_lib import LifeUserInterface
from cellboard import Cellboard

DEFAULT_FILENAME = 'Life_Dies.txt'
WIDTH = 9
HEIGHT = 9
FPS = 5
CELL_FORMAT = 'x'

max_generations = 0
max_oscillations = 0

generation = 0
period = 0
chronology = []

board = Cellboard()


def load_board(lines):
    global board
    matrix = []
    for line in lines:
        split_line = []
        for element in line:
            split_line.append(element)

        matrix.append(split_line)
    board = Cellboard(CELL_FORMAT, matrix)


def load_level():
    global max_generations
    global max_oscillations

    filename = input('Please type the name or directory of the file (don\'t type in anything for default file):')

    try:
        file = open(filename).read()
    except FileNotFoundError:
        file = open(DEFAULT_FILENAME).read()

    split_file = file.splitlines()

    max_generations = int(split_file[0])
    max_oscillations = int(split_file[1])

    load_board(split_file[2:])


def game_over():
    global board
    global generation
    global max_generations
    global period

    if generation >= max_generations:
        return True

    if period != 0:
        return True

    for row in board.cells:
        for cell in row:
            if cell == CELL_FORMAT:
                return False
    return True


def check_oscillation():
    global chronology
    global generation
    global max_generations
    global max_oscillations
    global board

    period = 0

    if len(chronology) <= max_oscillations:
        chronology.append(board)

        for i in range(len(chronology) - 1):
            if chronology[i] == board:
                period = len(chronology) - i - 1
    else:
        chronology = []
    return period


def event_handler(event):
    global board
    global generation
    global period
    if event.name == 'alarm':
        generation += 1
        board = board.reproduce(ui)
        period = check_oscillation()


load_level()

ui = LifeUserInterface(WIDTH, HEIGHT)
ui.set_animation_speed(FPS)
board.show(ui)

while True:

    event = ui.get_event()
    event_handler(event)

    if game_over():
        board.print_status(period, ui)
        break

ui.stay_open()
