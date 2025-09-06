from abc import ABC, abstractmethod
from typing import List

from .level_code import LevelCode

class ClassificationTree(ABC):

    @abstractmethod
    def is_domain_id_in_tree(self, domain_id: str) -> bool:
        pass

    @abstractmethod
    def get_reps(self, domain_id: str) -> List[LevelCode]:
        pass

    @abstractmethod
    def get_highest_rep(self, domain_id: str) -> LevelCode:
        pass

    @abstractmethod
    def get_number_for_domain_id(self, domain_id: str) -> str:
        pass

    @abstractmethod
    def remove_domain_id(self, domain_id: str):
        pass
