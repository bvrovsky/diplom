import pandas as pd
from tqdm import tqdm
from ..base import DataPreprocessor

class RemoveSingleCharacterWords(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame, text_column: str = 'text') -> pd.DataFrame:
        tqdm.pandas(desc="Удаление слов из одного символа")

        def remove_single_character_words(text):
            if not isinstance(text, str):
                return text, 0
            words = text.split()
            removed_count = sum(1 for word in words if len(word) == 1)
            cleaned_text = " ".join([word for word in words if len(word) > 1])
            return cleaned_text, removed_count

        results = dataframe[text_column].progress_apply(remove_single_character_words)
        
        dataframe[text_column], removed_counts = zip(*results)

        total_removed = sum(removed_counts)
        print(f"Общее количество удаленных слов из одного символа: {total_removed}")

        return dataframe