import pandas as pd
from ..base import DataHelper

class CountLabelValues(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame) -> None:
        if 'label' in dataframe.columns:
            print(dataframe['label'].value_counts())
        else:
            print("Колонка 'label' не найдена")