import re
import pandas as pd
from tqdm import tqdm
from ..base import DataPreprocessor

class RemoveNonCyrillic(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame, text_column: str = 'text') -> pd.DataFrame:
        tqdm.pandas(desc="Удаление не кириллических символов")

        removed_counts = []

        def remove_non_cyrillic(text):
            if not isinstance(text, str):
                removed_counts.append(0)
                return text
            removed = len(re.findall(r'[^А-яЁё\s]+', text))
            removed_counts.append(removed)
            cleaned_text = re.sub(r'[^А-яЁё\s]+', ' ', text)
            return cleaned_text
        
        dataframe[text_column] = dataframe[text_column].progress_apply(remove_non_cyrillic)

        total_removed = sum(removed_counts)
        print(f"Всего удалено некириллических символов: {total_removed}")

        return dataframe