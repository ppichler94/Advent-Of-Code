import numpy as np
from aocd.models import Puzzle

from mylib.aoc_basics import Day


class PartA(Day):
    def parse(self, text, data):
        data.text = text
        data.variable_indices = self.find_variables(text)

    @staticmethod
    def find_variables(text: str) -> dict[str, int]:
        variables = {}
        for line in text.splitlines():
            name, instruction = line.split(" is ")
            parts = instruction.split(" ")
            if name not in variables:
                variables[name] = len(variables)
            if parts[0] == "between":
                if parts[1] not in variables:
                    variables[parts[1]] = len(variables)
                if parts[3] not in variables:
                    variables[parts[3]] = len(variables)
            elif parts[1] == "from":
                if parts[2] not in variables:
                    variables[parts[2]] = len(variables)
        return variables

    def compute(self, data):
        return self.find_position("SHOVEL", data)

    def find_position(self, name: str, data):
        A, bx, by = self.build_matrix(data.text, data.variable_indices)

        x, res_x, _, _ = np.linalg.lstsq(A, bx)
        y, res_y, _, _ = np.linalg.lstsq(A, by)

        print(res_x, res_y)

        pos_x = round(x[data.variable_indices[name]])
        pos_y = round(y[data.variable_indices[name]])

        return f"{pos_x},{pos_y}"

    @staticmethod
    def build_matrix(text: str, variable_indices: dict[str, int]):
        A = np.zeros((len(text), len(variable_indices)), dtype=np.int32)
        bx = np.zeros(len(text), dtype=np.int32)
        by = np.zeros(len(text), dtype=np.int32)

        for index, line in enumerate(text.splitlines()):
            pos, instruction = line.split(" is ")
            parts = instruction.split(" ")
            if parts[0] == "at":  # u = offset
                x, y = [int(it) for it in parts[1].split(",")]
                idx = variable_indices[pos]
                A[index, idx] = 1
                A[index, idx] = 1
                bx[index] = x
                by[index] = y

            if parts[0] == "between":  # u = v + (v-w)/2 -> 2u - 3v + w = 0
                u = pos
                v = parts[1]
                w = parts[3]
                A[index, variable_indices[u]] = 2
                A[index, variable_indices[v]] = -1
                A[index, variable_indices[w]] = -1

            if parts[1] == "from":  # u = v + offset
                u = pos
                v = parts[2]
                x, y = [int(it) for it in parts[0].split(",")]
                A[index, variable_indices[u]] = 1
                A[index, variable_indices[v]] = -1
                bx[index] = x
                by[index] = y

        return A, bx, by

class PartB(PartA):
    def compute(self, data):
        return self.find_position("X", data)

    def get_example_input(self, puzzle: Puzzle):
        return None


Day.do_day(7, 2026, PartA, PartB)
