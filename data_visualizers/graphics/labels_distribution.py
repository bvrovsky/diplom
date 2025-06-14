import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from ..base import DataVisualizer

class LabelDistributionVisualizer(DataVisualizer):
    @staticmethod
    def visualize(df, label_column='label', max_labels_vertical=10):
        counts = df[label_column].value_counts()
        percentages = df[label_column].value_counts(normalize=True) * 100
        n_labels = len(counts)

        # Печать информации
        print(f"Обнаружено {n_labels} классов:\n")
        summary = pd.DataFrame({'Количество': counts, 'Доля (%)': percentages.round(2)})
        print(summary)

        # Настройка графика
        horizontal = n_labels > max_labels_vertical or any(len(str(lbl)) > 12 for lbl in counts.index)
        plt.figure(figsize=(10, max(4, min(0.4 * n_labels, 12))))

        if horizontal:
            counts = counts.sort_values()
            counts.plot(kind='barh', color='#E27D60')
            plt.xlabel('Количество примеров')
            plt.ylabel('Класс')

            for i, (label, count) in enumerate(counts.items()):
                plt.text(count + max(counts) * 0.01, i, f"{count}", va='center', fontsize=9)
        else:
            counts.plot(kind='bar', color='#E27D60')
            plt.xlabel('Класс')
            plt.ylabel('Количество примеров')
            plt.xticks(rotation=45, ha='right')

            for i, (label, count) in enumerate(counts.items()):
                plt.text(i, count + max(counts) * 0.01, f"{count}", ha='center', va='bottom', fontsize=9)

        plt.title('Распределение по классам')
        plt.tight_layout()
        plt.show()
