from .backbone_segment import BackboneSegment

class Terminus(BackboneSegment):

    def __init__(self, label: str, type_char: str):
        super().__init__()
        self.label = label
        self.type_char = type_char

    def get_type_char(self) -> str:
        return self.type_char

    @property
    def orientation(self):
        return "UP"

    @orientation.setter
    def orientation(self, value):
        # Terminus is always UP
        pass

    def __str__(self):
        return self.label

    def to_full_string(self) -> str:
        return str(self)
