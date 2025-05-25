import pandas as pd
from ..base import DataHelper

class UndersampleData(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame, label_column: str = 'label') -> pd.DataFrame:
        class_counts = dataframe[label_column].value_counts()
        print("Количество строк по классам до андерсемплинга:")
        print(class_counts)

        min_class_size = class_counts.min()
        balanced_df = pd.DataFrame()

        for label in class_counts.index:
            class_data = dataframe[dataframe[label_column] == label]
            class_data_sampled = class_data.sample(n=min_class_size, random_state=42)
            balanced_df = pd.concat([balanced_df, class_data_sampled])
        
        balanced_df.reset_index(drop=True, inplace=True)

        print("\nКоличество строк по классам после андерсемплинга:")
        print(balanced_df[label_column].value_counts())

        return balanced_df
