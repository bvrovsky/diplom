import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from ..base import DataPreprocessor

class TfidfVectorizerTransformer(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame,
                text_column: str = 'text',
                label_column: str = 'label',
                ngram_range: tuple = (1, 2),
                max_features: int = 10000,
                return_vectorizer: bool = False) -> tuple:
        """
        Преобразует текстовую колонку в разреженную матрицу признаков TF-IDF и возвращает метки.

        :param dataframe: исходный DataFrame
        :param text_column: имя колонки с текстом
        :param label_column: имя колонки с метками
        :param ngram_range: диапазон n-грамм (по умолчанию (1, 2))
        :param max_features: максимальное число признаков (по умолчанию 10000)
        :param return_vectorizer: возвращать ли векторизатор (по умолчанию False)
        :return: кортеж (X, y, vectorizer) если return_vectorizer=True, иначе (X, y)
        """
        russian_stopwords = stopwords.words("russian")
        corpus = dataframe[text_column].astype(str).tolist()

        vectorizer = TfidfVectorizer(ngram_range=ngram_range,
                                     max_features=max_features,
                                     stop_words=russian_stopwords)
        X = vectorizer.fit_transform(corpus)  # разреженная матрица

        y = dataframe[label_column]

        if return_vectorizer:
            return X, y, vectorizer
        else:
            return X, y