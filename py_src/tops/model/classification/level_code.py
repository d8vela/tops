from abc import ABC, abstractmethod

class LevelCode(ABC):
    """
    Interface for levels of a hierarchy. So, for example CATH is C=1, A=2, T=3, H=4 ...
    """

    @abstractmethod
    def get_level(self) -> int:
        """
        Return the position of the level in the hierarchy
        """
        pass

    @abstractmethod
    def get_name(self) -> str:
        """
        Return the name of the level
        """
        pass
