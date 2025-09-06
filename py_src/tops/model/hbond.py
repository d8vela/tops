from dataclasses import dataclass

@dataclass(frozen=True)
class HBond:
    amino_pos: int
    carboxyl_pos: int

    def max(self) -> int:
        return max(self.amino_pos, self.carboxyl_pos)

    def min(self) -> int:
        return min(self.amino_pos, self.carboxyl_pos)

    def __str__(self) -> str:
        return f"N{self.amino_pos}->O{self.carboxyl_pos}"
