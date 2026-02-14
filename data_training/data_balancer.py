import pandas as pd
from .base import DataTrainer

class BalanceData(DataTrainer):
    @staticmethod
    def process(dataframe: pd.DataFrame,
                label_column: str = 'label') -> pd.DataFrame:
        """
        Выполняет андерсемплинг, уменьшая количество экземпляров каждого класса
        до размера наименьшего класса.
        
        :param dataframe: pd.DataFrame, данные для балансировки
        :param label_column: str, имя колонки с метками (по умолчанию 'label')
        :return: pd.DataFrame, сбалансированные данные
        """
        class_counts = dataframe[label_column].value_counts()
        print("Количество строк по классам до андерсемплинга:")
        print(class_counts)

        min_class_size = class_counts.min()
        balanced_df = pd.concat([
            dataframe[dataframe[label_column] == label].sample(n=min_class_size, random_state=42)
            for label in class_counts.index
        ])

        balanced_df.reset_index(drop=True, inplace=True)

        print("\nКоличество строк по классам после андерсемплинга:")
        print(balanced_df[label_column].value_counts())

        return balanced_df
