import pandas as pd
from ..base import DataHelper

class RemoveDuplicateRows(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        before_count = dataframe.shape[0]
        dataframe = dataframe.drop_duplicates()
        print(f"Строк до/после удаления дубликатов: {before_count}/{dataframe.shape[0]}")
        return dataframe
