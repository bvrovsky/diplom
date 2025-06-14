from abc import ABC, abstractmethod
import pandas as pd

class DataVisualizer(ABC):
    @staticmethod
    @abstractmethod
    def visualize(*args, **kwargs) -> None:
        pass
