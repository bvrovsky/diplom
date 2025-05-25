from pymystem3 import Mystem
import pandas as pd
from tqdm import tqdm
from .base import DataPreprocessor

class TextLemmatizer(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame, text_column: str = 'text') -> pd.DataFrame:
        m = Mystem()
        result = []
        n_samples = 100
        break_str = 'br'

        for i in tqdm(range((dataframe.shape[0] // n_samples) + 1)):
            start = i * n_samples
            stop = start + n_samples
            sample = break_str.join(dataframe[text_column][start:stop].values)
            lemmas = m.lemmatize(sample)
            lemm_sample = ''.join(lemmas).split(break_str)
            result += lemm_sample
        
        dataframe[text_column] = pd.Series(result, index=dataframe.index)
        return dataframe