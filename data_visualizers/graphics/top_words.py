import matplotlib.pyplot as plt
from collections import Counter
from ..base import DataVisualizer

class TopWordsComparisonVisualizer(DataVisualizer):
    @staticmethod
    def visualize(df_before, df_after, text_column='text', top_n=20):
        def top_words(df):
            words = ' '.join(df[text_column].dropna().astype(str)).split()
            return dict(Counter(words).most_common(top_n))

        before = top_words(df_before)
        after = top_words(df_after)

        all_words = list(set(before) | set(after))
        freq_before = [before.get(w, 0) for w in all_words]
        freq_after = [after.get(w, 0) for w in all_words]

        x = range(len(all_words))
        width = 0.4

        plt.figure(figsize=(12, 6))
        plt.bar([i - width/2 for i in x], freq_before, width=width, label='До обработки', color='#4E84C4')
        plt.bar([i + width/2 for i in x], freq_after, width=width, label='После обработки', color='#55A868')

        plt.xticks(x, all_words, rotation=45, ha='right')
        plt.ylabel('Частота')
        plt.title(f'Сравнение топ-{top_n} слов до и после обработки')
        plt.legend()
        plt.tight_layout()
        plt.show()
