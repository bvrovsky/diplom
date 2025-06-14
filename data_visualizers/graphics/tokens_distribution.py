import matplotlib.pyplot as plt
from ..base import DataVisualizer

class TokenCountDistributionVisualizer(DataVisualizer):
    @staticmethod
    def visualize(df_raw, df_clean, text_column='text'):
        def word_counts(df):
            return df[text_column].dropna().apply(lambda x: len(str(x).split()))

        raw_counts = word_counts(df_raw)
        clean_counts = word_counts(df_clean)

        if raw_counts.empty:
            print("Набор данных до обработки не содержит подходящих текстов.")
            return
        if clean_counts.empty:
            print("Набор данных после обработки не содержит подходящих текстов.")
            return

        print("\nДо обработки:")
        print(f"  Минимальное количество слов: {raw_counts.min()}")
        print(f"  Среднее количество слов:     {raw_counts.mean():.2f}")
        print(f"  Максимальное количество слов: {raw_counts.max()}")

        print("\nПосле обработки:")
        print(f"  Минимальное количество слов: {clean_counts.min()}")
        print(f"  Среднее количество слов:     {clean_counts.mean():.2f}")
        print(f"  Максимальное количество слов: {clean_counts.max()}")

        plt.figure(figsize=(10, 5))
        plt.hist(raw_counts, bins=50, alpha=0.6, label='До обработки', color='gray')
        plt.hist(clean_counts, bins=50, alpha=0.6, label='После обработки', color='green')

        plt.xlabel('Количество слов в тексте')
        plt.ylabel('Частота')
        plt.title('Распределение количества слов в текстах')
        plt.legend()
        plt.tight_layout()
        plt.show()
