import pandas as pd
from tqdm import tqdm
from ..base import DataHelper

class RemoveEmptyRows(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        before_count = dataframe.shape[0]
        tqdm.pandas(desc="Удаление пустых строк")
        
        dataframe = dataframe.dropna(how='any')
        dataframe = dataframe[~dataframe.progress_apply(
            lambda x: x.str.strip().eq('').any(), axis=1)]
        
        print(f"Строк до/после удаления пустых: {before_count}/{dataframe.shape[0]}")
        return dataframe