import pandas as pd
from .base import FileSystem

class ExcelFileSystem(FileSystem):
    @staticmethod
    def read(file_path: str) -> pd.DataFrame:
        return pd.read_excel(file_path, sheet_name=0, header=None)

    @staticmethod
    def write(file_path: str, dataframe: pd.DataFrame) -> None:
        dataframe.to_excel(file_path, index=False, header=False)