import re
import pandas as pd
from tqdm import tqdm
from ..base import DataPreprocessor

class RemoveRepeatedCharsWords(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame, text_column: str = 'text') -> pd.DataFrame:
        tqdm.pandas(desc="Удаление слов с одинаковыми буквами в начале или конце")

        def remove_repeated_chars_words(text):
            if not isinstance(text, str):
                return text, 0
            words = text.split()
            removed_count = sum(1 for word in words if re.match(r'(.)\1+', word))
            cleaned_text = " ".join([word for word in words if not re.match(r'(.)\1+', word)])
            return cleaned_text, removed_count

        results = dataframe[text_column].progress_apply(remove_repeated_chars_words)

        dataframe[text_column], removed_counts = zip(*results)

        total_removed = sum(removed_counts)

        print(f"Общее количество удаленных слов с одинаковыми буквами: {total_removed}")

        return dataframe