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
        data.triangular_numbers = self.calculate_triangular_numbers(data.start + data.length)

        password = ""
        for i in range(data.length):
            seed_index = self.find_char_pos(data, data.start + i) - 1
            password += data.seed[seed_index]

        return password

    @staticmethod
    def calculate_triangular_numbers(until: int) -> dict[int, int]:
        triangular_numbers: dict[int, int] = {}
        num = 1
        idx = 1
        triangular_numbers[idx] = 1
        while num <= until:
            idx += 1
            num += idx
            triangular_numbers[idx] = num
        return triangular_numbers

    @staticmethod
    def find_char_pos(data, pos: int) -> int:
        while pos > len(data.seed):

            tri_offset = pos - len(data.seed)
            found_n = -1
            for n, tri_number in data.triangular_numbers.items():
                if tri_number >= tri_offset:
                    found_n = n
                    break

            assert(found_n != -1)

            offset = tri_offset - data.triangular_numbers[found_n] + found_n

            pos = 2 * found_n - offset

        return pos


class PartB(PartA):
    def part_config(self, data):
        data.start += 100_000_000_000_000

    def example_answer(self, puzzle: Puzzle):
        return "edebcaac"

Day.do_day(8, 2026, PartA, PartB)
