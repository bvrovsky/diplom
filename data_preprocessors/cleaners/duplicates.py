import re
import pandas as pd
from tqdm import tqdm
from ..base import DataPreprocessor

class RemoveDuplicateWords(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame, text_column='text') -> pd.DataFrame:
        def remove_duplicate_words(text):
            words = text.split()
            unique_words = list(dict.fromkeys(words))
            removed_count = len(words) - len(unique_words)
            return ' '.join(unique_words), removed_count

        tqdm.pandas(desc="Удаление повторяющихся слов")
        
        results = dataframe[text_column].progress_apply(lambda text: remove_duplicate_words(text))
        
        dataframe[text_column], removed_counts = zip(*results)

        total_removed = sum(removed_counts)
        print(f"Общее количество удаленных слов: {total_removed}")

        return dataframe