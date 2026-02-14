import pandas as pd
from gensim.models import Word2Vec
from tqdm import tqdm
from ..base import DataPreprocessor

class Word2VecVectorizer(DataPreprocessor):
    @staticmethod
    def process(dataframe: pd.DataFrame,
                text_column: str = 'text',
                label_column: str = 'label',
                vector_size: int = 100,
                window: int = 5,
                min_count: int = 2,
                workers: int = 4,
                return_model: bool = False) -> tuple[pd.DataFrame, Word2Vec] | pd.DataFrame:
        """
        Обучает модель Word2Vec и возвращает усреднённые векторы для каждого текста с сохранением меток.
        
        :param dataframe: pd.DataFrame, датафрейм с текстами
        :param text_column: str, колонка с текстом
        :param label_column: str, колонка с метками (сохраняется, если присутствует)
        :param vector_size: int, размерность векторов слов
        :param window: int, окно контекста
        :param min_count: int, минимальное количество вхождений слова
        :param workers: int, количество потоков
        :param return_model: bool, возвращать ли обученную модель Word2Vec
        :return: pd.DataFrame с векторами текстов (+ label, если был) или (DataFrame, модель)
        """
        tqdm.pandas(desc="Токенизация текста")
        tokenized_texts = dataframe[text_column].progress_apply(lambda x: str(x).split())

        print("Обучение модели Word2Vec...")
        model = Word2Vec(sentences=tokenized_texts,
                         vector_size=vector_size,
                         window=window,
                         min_count=min_count,
                         workers=workers)

        def get_mean_vector(tokens):
            vectors = [model.wv[token] for token in tokens if token in model.wv]
            if not vectors:
                return [0.0] * vector_size
            return list(pd.np.mean(vectors, axis=0))

        tqdm.pandas(desc="Генерация векторов Word2Vec")
        vectors_df = tokenized_texts.progress_apply(get_mean_vector).apply(pd.Series)
        vectors_df.columns = [f'w2v_{i}' for i in range(vector_size)]
        vectors_df.index = dataframe.index

        # Добавляем колонку меток, если она есть
        if label_column in dataframe.columns:
            vectors_df[label_column] = dataframe[label_column]

        print(f"Word2Vec: Векторизация завершена. Размерность: {vectors_df.shape}")

        return (vectors_df, model) if return_model else vectors_df
