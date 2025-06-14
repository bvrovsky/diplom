import matplotlib.pyplot as plt
from ..base import DataVisualizer

class TextLengthDistributionVisualizer(DataVisualizer):
    @staticmethod
    def visualize(df_before, df_after, text_column='text'):
        plt.style.use('ggplot')

        def get_lengths(df):
            texts = df[text_column].dropna()
            texts = texts[texts.apply(lambda x: isinstance(x, str))]
            return [len(text) for text in texts]

        lengths_before = get_lengths(df_before)
        lengths_after = get_lengths(df_after)

        if not lengths_before:
            print("Набор данных до обработки не содержит подходящих текстов.")
            return
        if not lengths_after:
            print("Набор данных после обработки не содержит подходящих текстов.")
            return

        def print_stats(lengths, label):
            print(f"\n{label}:")
            print(f"  Минимальная длина:  {min(lengths)} символов")
            print(f"  Средняя длина:      {sum(lengths)/len(lengths):.2f} символов")
            print(f"  Максимальная длина: {max(lengths)} символов")

        print_stats(lengths_before, "До обработки")
        print_stats(lengths_after, "После обработки")

        plt.figure(figsize=(10, 5))
        plt.hist(lengths_before, bins=50, alpha=0.6, label='До обработки', color='#4E84C4', edgecolor='black')
        plt.hist(lengths_after, bins=50, alpha=0.6, label='После обработки', color='#55A868', edgecolor='black')

        plt.title('Сравнение распределения длины текстов')
        plt.xlabel('Длина текста (в символах)')
        plt.ylabel('Частота')
        plt.legend()
        plt.tight_layout()
        plt.show()
