from math import sqrt, ceil

from aocd.models import Puzzle

from mylib.aoc_basics import Day


# Idea: use triangle numbers to determine the correct index in the string
# start from the target and go down until we are in the seed

class PartA(Day):
    def parse(self, text: str, data):
        lines = text.splitlines()
        data.seed = lines[0].split(": ")[1]
        data.start = int(lines[1].split(": ")[1])
        data.length = int(lines[2].split(": ")[1])

    def compute(self, data):
        password = ""
        for i in range(data.length):
            seed_index = self.find_char_pos(data, data.start + i) - 1
            password += data.seed[seed_index]

        return password

    @staticmethod
    def find_char_pos(data, pos: int) -> int:
        while pos > len(data.seed):
            tri_offset = pos - len(data.seed)
            n = ceil((-1 + sqrt(1 + 8 * tri_offset)) / 2)
            assert (n > 0)

            tri_number = n * (n + 1) // 2
            offset = tri_offset - tri_number + n

            pos = 2 * n - offset

        return pos


class PartB(PartA):
    def part_config(self, data):
        data.start += 100_000_000_000_000

    def example_answer(self, puzzle: Puzzle):
        return "edebcaac"


Day.do_day(8, 2026, PartA, PartB)
