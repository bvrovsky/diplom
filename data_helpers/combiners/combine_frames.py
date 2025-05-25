import pandas as pd
from ..base import DataHelper

class CombineDataFrames(DataHelper):
    @staticmethod
    def process(df1: pd.DataFrame, df2: pd.DataFrame) -> pd.DataFrame:
        print(f"Количество строк в первом DataFrame: {len(df1)}")
        print(f"Количество строк во втором DataFrame: {len(df2)}")

        combined_dataframe = pd.concat([df1, df2], ignore_index=True)

        print(f"Количество строк в объединённом DataFrame: {len(combined_dataframe)}")
        return combined_dataframe
