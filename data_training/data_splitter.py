from sklearn.model_selection import train_test_split
import pandas as pd

class DataSplitter:
    def __init__(self, dataframe: pd.DataFrame):
        """
        Инициализация класса для разделения данных на обучающую и тестовую выборки.
        
        Параметры:
        - dataframe: pd.DataFrame, данные для разделения.
        """
        self.dataframe = dataframe

    def split_data(self, test_size: float = 0.2, random_state: int = 12348) -> tuple:
        """
        Разделяет данные на обучающую и тестовую выборки, сохраняя пропорции меток.
        
        Параметры:
        - test_size: float, доля тестовых данных (по умолчанию 0.2).
        - random_state: int, seed для воспроизводимости (по умолчанию 12348).
        
        Возвращает:
        - train: pd.DataFrame, обучающая выборка.
        - test: pd.DataFrame, тестовая выборка.
        """
        # Разделяем данные
        train, test = train_test_split(self.dataframe,
                                       test_size=test_size,
                                       random_state=random_state,
                                       stratify=self.dataframe['label'])  # Сохранение пропорций меток
        
        # Выводим размеры выборок
        print("Размер обучающей выборки:", train.shape)
        print("Размер тестовой выборки:", test.shape)
        
        return train, test

    def compare_label_distribution(self, train: pd.DataFrame, test: pd.DataFrame) -> None:
        """
        Сравнивает распределение целевого признака 'label' в обучающей и тестовой выборке.
        
        Параметры:
        - train: pd.DataFrame, обучающая выборка.
        - test: pd.DataFrame, тестовая выборка.
        """
        for sample, name in zip([train, test], ['Обучающая', 'Тестовая']):
            label_distribution = sample['label'].value_counts(normalize=True)
            print(f"\nРаспределение меток в {name} выборке:")
            print(label_distribution)