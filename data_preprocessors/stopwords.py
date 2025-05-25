import nltk
from nltk.corpus import stopwords as nltk_stopwords
import pandas as pd
from tqdm import tqdm
from .base import DataPreprocessor

class StopWordsRemover(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame, text_column: str = 'text') -> pd.DataFrame:
        nltk_stopwords_set = set(nltk_stopwords.words('russian'))
        tqdm.pandas(desc="Удаление стоп-слов")

        def remove_stopwords(text):
            if not isinstance(text, str):
                return text, 0
            words = text.split()
            removed_count = sum(1 for word in words if word in nltk_stopwords_set)
            cleaned_text = " ".join([word for word in words if word not in nltk_stopwords_set])
            return cleaned_text, removed_count

        results = dataframe[text_column].progress_apply(remove_stopwords)
        dataframe[text_column], removed_counts = zip(*results)
        print(f"Общее количество удаленных стоп-слов: {sum(removed_counts)}")
        return dataframe