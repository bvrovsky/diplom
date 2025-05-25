import pandas as pd
from tqdm import tqdm
from ..base import DataPreprocessor

class ToLowerCase(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame, text_column: str = 'text') -> pd.DataFrame:
        tqdm.pandas(desc="Приведение к нижнему регистру")

        def to_lower_case(text):
            if not isinstance(text, str):
                return text, 0
            lowered = text.lower()
            changed = sum(1 for c1, c2 in zip(text, lowered) if c1 != c2 and c1.isalpha())
            return lowered, changed

        results = dataframe[text_column].progress_apply(to_lower_case)
        dataframe[text_column], changed_counts = zip(*results)

        print(f"Общее количество приведенных к нижнему регистру символов: {sum(changed_counts)}")
        return dataframe
