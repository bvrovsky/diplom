import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

class LabelDistributionPlotter:
    def __init__(self, dataframe: pd.DataFrame, label_column: str = 'label'):
        """
        Инициализация класса для построения графика распределения значений в колонке 'label'.
        
        :param dataframe: pd.DataFrame, данные для анализа.
        :param label_column: str, имя колонки с метками (по умолчанию 'label').
        """
        self.dataframe = dataframe
        self.label_column = label_column

    def plot_distribution(self) -> None:
        """
        Строит график распределения уникальных значений в колонке 'label'.
        """
        # Подсчитываем количество уникальных значений в колонке
        label_counts = self.dataframe[self.label_column].value_counts()

        # Настройки для визуализации
        plt.figure(figsize=(8, 6))
        sns.barplot(x=label_counts.index, y=label_counts.values, palette='Set2')

        # Настройки для осей и заголовка
        plt.title(f'Распределение значений в колонке {self.label_column}', fontsize=14)
        plt.xlabel('Значения метки', fontsize=12)
        plt.ylabel('Количество', fontsize=12)
        plt.xticks(rotation=45)

        # Показываем график
        plt.tight_layout()
        plt.show()
