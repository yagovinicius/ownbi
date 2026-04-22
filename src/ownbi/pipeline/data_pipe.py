from ownbi.input.base_loader import BaseLoader

class DataPipe:
    
    def __init__(self, loader: BaseLoader):
        self.loader = loader

    def load(self):
        df = (
            self.loader
            .extract()
            .get_df()
        )

        return df
