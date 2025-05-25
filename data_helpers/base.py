from abc import ABC, abstractmethod
import pandas as pd

class DataHelper(ABC):
    @staticmethod
    @abstractmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        """
        Статический метод для обработки данных.
        Параметры:
        - dataframe: pd.DataFrame, датафрейм для обработки
        Возвращает:
        - pd.DataFrame, обработанный датафрейм
        """
        pass