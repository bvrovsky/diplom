import pandas as pd
from sklearn.model_selection import train_test_split
from .base import DataTrainer

class SplitData(DataTrainer):
    @staticmethod
    def process(dataframe: pd.DataFrame,
                test_size: float = 0.2,
                random_state: int = 12348,
                label_column: str = 'label') -> tuple[pd.DataFrame, pd.DataFrame]:
        """
        Статический метод для разделения данных на обучающую и тестовую выборки с сохранением пропорций меток.
        
        Параметры:
        - dataframe: pd.DataFrame, исходные данные
        - test_size: float, доля тестовой выборки (по умолчанию 0.2)
        - random_state: int, seed для воспроизводимости (по умолчанию 12348)
        - label_column: str, имя колонки с метками (по умолчанию 'label')
        
        Возвращает:
        - (train_df, test_df): кортеж датафреймов
        """
        train_df, test_df = train_test_split(
            dataframe,
            test_size=test_size,
            random_state=random_state,
            stratify=dataframe[label_column]
        )

        print(f"Размер обучающей выборки: {train_df.shape}")
        print(f"Размер тестовой выборки: {test_df.shape}")

        print("\nРаспределение меток в обучающей выборке:")
        print(train_df[label_column].value_counts(normalize=True))

        print("\nРаспределение меток в тестовой выборке:")
        print(test_df[label_column].value_counts(normalize=True))

        return train_df, test_df
