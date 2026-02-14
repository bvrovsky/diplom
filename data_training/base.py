from abc import ABC, abstractmethod
import pandas as pd

class DataTrainer(ABC):
    @staticmethod
    @abstractmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        pass