import re
import pandas as pd
from tqdm import tqdm
from ..base import DataPreprocessor

class RemoveExtraSpaces(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame, text_column: str = 'text') -> pd.DataFrame:
        tqdm.pandas(desc="Удаление лишних пробелов")

        def remove_extra_spaces(text):
            if not isinstance(text, str):
                return text, 0
            original_space_count = len(re.findall(r'\s+', text))
            cleaned_text = re.sub(r'\s+', ' ', text).strip()
            removed_count = original_space_count - len(re.findall(r'\s+', cleaned_text))
            return cleaned_text, removed_count

        results = dataframe[text_column].progress_apply(remove_extra_spaces)
        dataframe[text_column], removed_counts = zip(*results)
        print(f"Удалено пробелов: {sum(removed_counts)}")
        return dataframe