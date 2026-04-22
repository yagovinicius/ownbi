from abc import ABC, abstractmethod
from typing import Self

class BaseLoader(ABC):
    def __init__(self):
        self._df = None

    def get_df(self):
        if self._df is None:
            raise RuntimeError('The DataFrame has not yet been generated. Call the "extract()" method first.')
        return self._df
    
    @abstractmethod
    def extract(self) -> Self:
        ...