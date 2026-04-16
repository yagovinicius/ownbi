import pandas as pd
from pathlib import Path

class DataLoader:

    ACCEPTED_TYPES = ['.csv', '.xlsx', '.xls', '.json', '.parquet']
    LIMIT_SIZE = 50

    def __init__(self, file_path):
        self.id = None
        self.file_path = Path(file_path)
        self.parquet_path = None
        self.df = None

        self.__file_check()
        
    def convert_file(self):
        
        match self.__get_file_type():
            case '.csv':
                self.df = pd.read_csv(self.file_path)
            case '.xlsx' | '.xls':
                self.df = pd.read_excel(self.file_path)
            case '.json':
                self.df = pd.read_json(self.file_path)
            case '.parquet':
                self.df = pd.read_parquet(self.file_path)
            case _:
                raise NotImplementedError(f'New format to convert {self.__get_file_type()} was not included in this method yet. Wait for updates or use a different version from the repository.')
            
        return self

    def get_df(self) -> pd.DataFrame:
        if self.df is None:
            raise RuntimeError('The DataFrame has not yet been generated. Call the "convert_file()" method first.')
        return self.df
    
    def __file_check(self):
        # type limiter
        file_type = self.__get_file_type()
        if file_type not in self.ACCEPTED_TYPES:
            file_type = file_type if file_type != '' else 'unrecognized'
            raise TypeError(f'Unsupported format: {file_type}')
        
        # size limiter
        file_size = self.__get_file_size()
        if file_size > self.LIMIT_SIZE:
            raise ValueError(f'File size exceeds the limit of {self.LIMIT_SIZE}MB')
        
        # check file size
        if file_size == 0:
            raise ValueError('The file is empty')
        
        print('File upload successful!')
        return self
            
    def __get_file_type(self):
        return self.file_path.suffix.lower()
    
    def __get_file_size(self):
        return self.file_path.stat().st_size / (1024**2)
