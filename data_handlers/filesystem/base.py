from abc import ABC, abstractmethod
import pandas as pd

class FileSystem(ABC):
    @abstractmethod
    def read(self, file_path: str) -> pd.DataFrame:
        pass

    @abstractmethod
    def write(self, file_path: str, dataframe: pd.DataFrame) -> None:
        pass