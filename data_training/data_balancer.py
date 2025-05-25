import pandas as pd

class DataBalancer:
    def __init__(self, dataframe: pd.DataFrame, label_column: str = 'label'):
        """
        Инициализация класса DataBalancer для балансировки данных.
        
        :param dataframe: pd.DataFrame, данные для балансировки.
        :param label_column: str, имя колонки с метками (по умолчанию 'label').
        """
        self.dataframe = dataframe
        self.label_column = label_column

    def undersample_data(self) -> pd.DataFrame:
        """
        Выполняет андерсемплинг, уменьшая количество экземпляров в большем классе до размера меньшего класса.
        
        :return: pd.DataFrame, данные после андерсемплинга.
        """
        # Считаем количество записей для каждого класса
        class_counts = self.dataframe[self.label_column].value_counts()
        
        # Находим минимальный размер класса
        min_class_size = class_counts.min()
        
        # Создаем пустой DataFrame для сбалансированных данных
        balanced_df = pd.DataFrame()

        # Для каждого класса выбираем случайное подмножество данных, равное минимальному размеру
        for label in class_counts.index:
            # Выбираем случайные индексы для каждого класса
            class_data = self.dataframe[self.dataframe[self.label_column] == label]
            class_data_sampled = class_data.sample(n=min_class_size, random_state=42)  # Сэмплинг без повторений
            balanced_df = pd.concat([balanced_df, class_data_sampled])
        
        # Сбрасываем индексы для финального DataFrame
        balanced_df.reset_index(drop=True, inplace=True)
        
        self.dataframe = balanced_df  # Обновляем self.dataframe

        return self.dataframe