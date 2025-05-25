import pandas as pd
from ..base import DataHelper

class FilterLabels(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        if 'label' not in dataframe.columns:
            print("Колонка 'label' не найдена")
            return dataframe
        
        before_filtering = dataframe.shape[0]

        preserved = dataframe[dataframe['label'].isin(['neutral', 'negative', 'positive'])]
        numeric = dataframe[~dataframe['label'].isin(['neutral', 'negative', 'positive'])].copy()

        numeric['label'] = pd.to_numeric(numeric['label'], errors='coerce')
        numeric = numeric.dropna(subset=['label'])
        numeric = numeric[(numeric['label'] >= -2) & (numeric['label'] <= 2)]

        result = pd.concat([numeric, preserved]).sort_index()

        print(f"Строк до/после фильтрации: {before_filtering}/{result.shape[0]}")
        return result
