import pandas as pd
from abc import ABC, abstractmethod
from tqdm import tqdm

# Интерфейс для обработчиков данных (Принцип единой ответственности)
class DataHelper(ABC):
    @staticmethod
    @abstractmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        """
        Статический метод для обработки данных.

        Параметры:
        - dataframe: pd.DataFrame, датафрейм, с которым будет выполнена операция.

        Возвращает:
        - pd.DataFrame, обработанный датафрейм.
        """
        pass

    
# Класс для объединения двух DataFrame
class CombineDataFrames(DataHelper):
    @staticmethod
    def process(df1: pd.DataFrame, df2: pd.DataFrame) -> pd.DataFrame:
        """
        Объединяет два DataFrame и возвращает результат.

        Параметры:
        - df1: pd.DataFrame, первый датафрейм.
        - df2: pd.DataFrame, второй датафрейм.

        Возвращает:
        - pd.DataFrame, объединенный датафрейм.
        """
        combined_dataframe = pd.concat([df1, df2], ignore_index=True)
        return combined_dataframe

class UndersampleData(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame, label_column: str = 'label') -> pd.DataFrame:
        """
        Выполняет андерсемплинг, уменьшая количество экземпляров в большем классе до размера меньшего класса.
        
        :param dataframe: pd.DataFrame, данные для балансировки.
        :param label_column: str, имя колонки с метками (по умолчанию 'label').
        :return: pd.DataFrame, данные после андерсемплинга.
        """
        # Считаем количество записей для каждого класса
        class_counts = dataframe[label_column].value_counts()
        
        # Находим минимальный размер класса
        min_class_size = class_counts.min()
        
        # Создаем пустой DataFrame для сбалансированных данных
        balanced_df = pd.DataFrame()

        # Для каждого класса выбираем случайное подмножество данных, равное минимальному размеру
        for label in class_counts.index:
            # Выбираем случайные индексы для каждого класса
            class_data = dataframe[dataframe[label_column] == label]
            class_data_sampled = class_data.sample(n=min_class_size, random_state=42)  # Сэмплинг без повторений
            balanced_df = pd.concat([balanced_df, class_data_sampled])
        
        # Сбрасываем индексы для финального DataFrame
        balanced_df.reset_index(drop=True, inplace=True)

        return balanced_df

# Класс для подсчета уникальных значений в колонке 'label'
class CountLabelValues(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame) -> None:
        """
        Подсчитывает количество уникальных значений в колонке 'label' и выводит их.

        Параметры:
        - dataframe: pd.DataFrame, датафрейм, в котором необходимо подсчитать уникальные значения в колонке 'label'.

        Возвращает:
        - None
        """
        if 'label' in dataframe.columns:
            label_counts = dataframe['label'].value_counts()
            print(label_counts)  # Выводим подсчет значений на экран
        else:
            print("В DataFrame нет колонки 'label'.")


# Класс для фильтрации значений в пределах диапазона -2..2 в колонке 'label'
class FilterLabels(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        """
        Фильтрует DataFrame, удаляя строки с нечисловыми значениями и значения вне диапазона от -2 до 2 в колонке 'label'.

        Параметры:
        - dataframe: pd.DataFrame, датафрейм для фильтрации.

        Возвращает:
        - pd.DataFrame, отфильтрованный датафрейм.
        """
        before_filtering = dataframe.shape[0]

        if 'label' in dataframe.columns:
            dataframe['label'] = pd.to_numeric(dataframe['label'], errors='coerce')
            dataframe = dataframe.dropna(subset=['label'])
            dataframe = dataframe[(dataframe['label'] >= -2) & (dataframe['label'] <= 2)]
            after_filtering = dataframe.shape[0]
            print(f"Количество строк до фильтрации меток: {before_filtering}")
            print(f"Количество строк после фильтрации меток: {after_filtering}")
        else:
            print("В DataFrame нет колонки 'label'.")

        return dataframe


# Класс для удаления дубликатов
class RemoveDuplicateRows(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        """
        Удаляет дубликаты из DataFrame и выводит информацию о количестве строк до и после.

        Параметры:
        - dataframe: pd.DataFrame, датафрейм для удаления дубликатов.

        Возвращает:
        - pd.DataFrame, датафрейм без дубликатов.
        """
        before_count = dataframe.shape[0]
        dataframe.drop_duplicates(inplace=True)
        after_count = dataframe.shape[0]
        print(f"Количество строк до удаления дубликатов: {before_count}")
        print(f"Количество строк после удаления дубликатов: {after_count}")
        return dataframe
    
# Класс для перевода числовых значений в категории
class TranslateLabels(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        """
        Переводит числовые значения в колонке 'label' в категории 'negative', 'neutral' и 'positive'.

        Параметры:
        - dataframe: pd.DataFrame, датафрейм с колонкой 'label', в которой необходимо провести замену значений.

        Возвращает:
        - pd.DataFrame, датафрейм с обновленной колонкой 'label'.
        """
        if 'label' in dataframe.columns:
            label_map = {
                -2: 'negative', -1: 'negative',  # -2 и -1 переводим в 'negative'
                0: 'neutral',                     # 0 переводим в 'neutral'
                1: 'positive', 2: 'positive'      # 1 и 2 переводим в 'positive'
            }
            dataframe['label'] = dataframe['label'].map(label_map)
            dataframe = dataframe.dropna(subset=['label'])
        else:
            print("В DataFrame нет колонки 'label'.")
        return dataframe


class RemoveEmptyRows(DataHelper):
    @staticmethod
    def process(dataframe: pd.DataFrame) -> pd.DataFrame:
        """
        Удаляет строки, где в любом столбце содержатся пустые значения (NaN или пустые строки).

        Параметры:
        - dataframe: pd.DataFrame, датафрейм для удаления пустых строк.

        Возвращает:
        - pd.DataFrame, датафрейм без пустых строк.
        """
        before_count = dataframe.shape[0]

        # Применяем tqdm для отображения прогресса
        tqdm.pandas(desc="Удаление пустых строк")

        # Сначала удаляем строки с NaN значениями
        dataframe = dataframe.dropna(how='any')  # Удаляет строки с любыми NaN значениями

        # Затем удаляем строки, содержащие пустые строки после применения strip
        dataframe = dataframe[~dataframe.progress_apply(lambda x: x.str.strip().eq('').any(), axis=1)]

        after_count = dataframe.shape[0]
        print(f"Количество строк до удаления пустых строк: {before_count}")
        print(f"Количество строк после удаления пустых строк: {after_count}")
        return dataframe