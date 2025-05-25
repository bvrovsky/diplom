import os
import pandas as pd
from .filesystem.excel import ExcelFileSystem

class DataLoader:
    @staticmethod
    def load_data(path_main: str, file_name: str, file_system=ExcelFileSystem) -> pd.DataFrame:
        file_path = os.path.join(path_main, file_name)
        data = file_system.read(file_path)
        data.columns = ['text', 'label']

        print(f"Файл успешно импортирован: {file_path}")
        return data