import matplotlib.pyplot as plt
from itertools import cycle
from tqdm import tqdm
import numpy as np
from ..base import DataVisualizer

class TextLengthDistributionByLabelVisualizer(DataVisualizer):
    @staticmethod
    def visualize(df, text_column='text', label_column='label', max_bin=100):
        df = df.dropna(subset=[text_column, label_column])
        
        all_lengths = [len(str(text)) for text in df[text_column]]
        max_len_limit = int(np.percentile(all_lengths, 95))  # 95-й перцентиль длины
        
        label_names = df[label_column].unique()
        lengths_by_label = []
        
        base_colors = ["#d11141", "#ffc425", "#00b159", "#C3D7A4", "#8c8c8c"]
        color_cycle = cycle(base_colors)
        colors = [next(color_cycle) for _ in label_names]
        
        for label in tqdm(label_names, desc="Подсчет длины текстов по меткам"):
            texts = df[df[label_column] == label][text_column]
            label_lengths = [len(str(text)) for text in texts if len(str(text)) <= max_len_limit]
            lengths_by_label.append(label_lengths)
            
            if label_lengths:
                print(f"{label}: мин={min(label_lengths)}, ср={sum(label_lengths)/len(label_lengths):.2f}, макс={max(label_lengths)}")
            else:
                print(f"{label}: нет данных")

        bins = min(max_bin, max_len_limit)
        bins = np.linspace(0, max_len_limit, bins)
        
        plt.figure(figsize=(12, 6))
        plt.hist(lengths_by_label, bins=bins, stacked=True, color=colors, label=label_names, edgecolor='black')
        plt.xlabel('Длина текста (символы)')
        plt.ylabel('Количество текстов')
        plt.title('Распределение длины текстов по меткам')
        plt.xlim(0, max_len_limit)
        plt.xticks(rotation=45, ha='right')
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.legend()
        plt.tight_layout()
        plt.show()