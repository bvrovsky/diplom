import pandas as pd
from tqdm import tqdm
from .base import DataPreprocessor

class TextTokenizer(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame, text_column: str = 'text') -> pd.DataFrame:

        tqdm.pandas(desc="Токенизация текста")

        dataframe[text_column] = dataframe[text_column].progress_apply(
            lambda text: word_tokenize(str(text))
        )

        return dataframe