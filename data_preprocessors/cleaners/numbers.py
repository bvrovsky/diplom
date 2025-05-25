import re
import pandas as pd
from tqdm import tqdm
from ..base import DataPreprocessor

class RemoveNumbers(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame, text_column: str = 'text') -> pd.DataFrame:
        tqdm.pandas(desc="Удаление чисел")

        def remove_numbers(text):
            if not isinstance(text, str):
                return text, 0
            numbers_removed = len(re.findall(r'\d+', text))
            cleaned_text = re.sub(r'\d+', ' ', text)
            return cleaned_text, numbers_removed

        results = dataframe[text_column].progress_apply(remove_numbers)
        dataframe[text_column], removed_counts = zip(*results)
        print(f"Общее количество удаленных чисел: {sum(removed_counts)}")
        return dataframe