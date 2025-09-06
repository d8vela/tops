from .level_code import LevelCode

class CathLevelCode(LevelCode):

    def __init__(self, name: str, level: int):
        self._name = name
        self._level = level

    def get_level(self) -> int:
        return self._level

    def get_name(self) -> str:
        return self._name

    def __str__(self) -> str:
        return self._name

R = CathLevelCode("Root", -1)
C = CathLevelCode("Class", 0)
A = CathLevelCode("Architecture", 1)
T = CathLevelCode("Topology", 2)
H = CathLevelCode("Homologous Superfamily", 3)
S = CathLevelCode("Sequence Family (S35)", 4)
O = CathLevelCode("Orthologous Family (S60)", 5)
L = CathLevelCode("Like Domain (S95)", 6)
I = CathLevelCode("Identical domain (S100)", 7)
D = CathLevelCode("Domain counter", 8)

# In place of an enum, just use a list
values = [R, C, A, T, H, S, O, L, I, D]
