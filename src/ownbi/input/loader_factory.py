from ownbi.input.loaders import FileLoader, SqlLoader, APILoader

class LoaderFactory:
    @staticmethod
    def create(source_type: str, **kwargs):
        match source_type:
            case 'file':
                return FileLoader(**kwargs)
            case 'sql':
                raise NotImplementedError('We are working on it...')
            case 'api':
                raise NotImplementedError('We are working on it...')
            case _:
                raise ValueError(f'Invalid source_type {source_type}.\n Try: file, sql or api')