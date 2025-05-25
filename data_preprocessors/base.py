from abc import ABC, abstractmethod
import pandas as pd

class DataPreprocessor(ABC):
    @staticmethod
    @abstractmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        pass