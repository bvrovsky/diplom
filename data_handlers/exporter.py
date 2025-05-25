import os
import pandas as pd
from .filesystem.excel import ExcelFileSystem

class DataExporter:
    @staticmethod
    def export_data(dataframe: pd.DataFrame, path_main: str, file_name: str, file_system=ExcelFileSystem) -> None:
        file_path = os.path.join(path_main, file_name)
        file_system.write(file_path, dataframe)

        print(f"Файл успешно экспортирован: {file_path}")