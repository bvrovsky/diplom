import pandas as pd
from ..base import DataHelper

class TranslateLabels(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        if 'label' in dataframe.columns:
            label_map = {-2: 'negative', -1: 'negative',
                         0: 'neutral',
                         1: 'positive', 2: 'positive'}
            dataframe['label'] = dataframe['label'].map(label_map)
            dataframe = dataframe.dropna(subset=['label'])
        return dataframe