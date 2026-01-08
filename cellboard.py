""" Class: Cellboard
Created on 09 dic. 2020
@author: L.G.Baracco """


class Cellboard:
    '''Single state of the whole cell population in a specific generation'''

    def __init__(self, cell_format='x', cells=[]):
        self.CELL_FORMAT = cell_format
        self.cells = cells

    def add_cell(self, x, y):
        self.cells[y][x] = 'x'

    def remove_cell(self, x, y):
        self.cells[y][x] = ' '

    def add_row(self, row):
        self.cells.append(row)

    def empty(self):
        self.cells = []

    def show(self, ui):
        ui.clear()
        for i in range(len(self.cells)):
            for j in range(len(self.cells[i])):
                if self.cells[i][j] == self.CELL_FORMAT:
                    ui.place(j, i, ui.ALIVE)
                else:
                    ui.place(j, i, ui.DEAD)

        ui.show()

    def copy(self):
        copy = Cellboard()
        copy.empty()
        for row in self.cells:
            copy_row = []
            for element in row:
                copy_row.append(element)
            copy.add_row(copy_row)
        return copy

    def neighbours(self, x, y):
        neighbours = 0

        if x != 0:
            if self.cells[y][x-1] == self.CELL_FORMAT:
                neighbours += 1

        if x != len(self.cells[0])-1:
            if self.cells[y][x+1] == self.CELL_FORMAT:
                neighbours += 1

        if y != 0:
            if self.cells[y-1][x] == self.CELL_FORMAT:
                neighbours += 1

        if y != len(self.cells[0])-1:
            if self.cells[y+1][x] == self.CELL_FORMAT:
                neighbours += 1

        if x != 0 and y != 0:
            if self.cells[y-1][x-1] == self.CELL_FORMAT:
                neighbours += 1

        if x != len(self.cells[0])-1 and y != len(self.cells[0])-1:
            if self.cells[y+1][x+1] == self.CELL_FORMAT:
                neighbours += 1

        if x != 0 and y != len(self.cells[0])-1:
            if self.cells[y+1][x-1] == self.CELL_FORMAT:
                neighbours += 1

        if x != len(self.cells[0])-1 and y != 0:
            if self.cells[y-1][x+1] == self.CELL_FORMAT:
                neighbours += 1

        return neighbours

    def reproduce(self, ui):
        child = self.copy()
        for i in range(len(self.cells)):
            for j in range(len(self.cells[i])):
                if self.cells[i][j] == self.CELL_FORMAT:
                    if self.neighbours(j, i) <= 1 or self.neighbours(j, i) >= 4:
                        child.remove_cell(j, i)
                        ui.place(j, i, ui.DEAD)
                elif self.neighbours(j, i) == 3:
                    child.add_cell(j, i)
                    ui.place(j, i, ui.ALIVE)
        ui.show()
        return child

    def print_status(self, period, ui):
        if period > 1:
            ui.print_('Game over! The figure was an oscillator with period' + str(period))
        elif period == 1:
            ui.print_('Game over! The figure was a still figure')
        else:
            for row in self.cells:
                for element in row:
                    if element == self.CELL_FORMAT:
                        ui.print_('Maximum generation reached, but figure was not yet exhausted.')
                        return
            ui.print_('The figure is dead!')

    def __eq__(self, other_object):
        if not isinstance(other_object, Cellboard):
            return False

        for i in range(len(self.cells)):
            for j in range(len(self.cells[i])):
                if self.cells[i][j] != other_object.cells[i][j]:
                    return False

        return True
