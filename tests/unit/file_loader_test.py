import pytest
from pathlib import Path
from ownbi.input.loaders.file_loader import FileLoader

VALID_FILES = [
    'tests/storage_test/mercado.parquet',
    'tests/testing_files/file_example_XLS_5000.xls',
    'tests/testing_files/file_example_XLSX_5000.xlsx',
    'tests/testing_files/1 MB 5 Level Formatted.json',
    'tests/testing_files/annual-enterprise-survey-2024-financial-year-provisional-size-bands.csv'
]

INVALID_FILES = [
    '',
    '123',
    'tests/testing_files/images.png',
    'tests/testing_files/pdf_sample_2.pdf',
    'tests/testing_files/sample.doc',
]

@pytest.fixture(params=VALID_FILES)
def valid_loader(request):
    return FileLoader(file_path=request.param)

class TestFileLoader:

    '''
    FileLoader Test | BACKLOG:

    // Instantiation (Initialization) Tests
    1. Instantiate successfully with valid format and size.
    2. Reject instantiation with invalid formats (raises TypeError).
    3. Reject instantiation with invalid size (raises ValueError).

    // Conversion Tests
    4. Convert successfully for all valid formats.
    5. Reject conversion with not implemented format (raises NotImplementedError)

    // Get DataFrame Tests (Finalization)
    6. Start and reject empty input (raises RuntimeError).
    '''

    # 1. Instantiation (Happy Path)
    def test_instantiation_must_accept_valid_files(self, valid_loader):
        assert isinstance(valid_loader, FileLoader)

    # 2. Instantiation (Sad Path - Format)
    @pytest.mark.parametrize('invalid_file', INVALID_FILES)
    def test_instantiation_must_reject_invalid_formats(self, invalid_file):
        with pytest.raises(TypeError, match=f'Unsupported format: {Path(invalid_file).suffix}'):
            FileLoader(file_path=invalid_file)


    # 3. Instantiation (Sad Path - Limit Size)
    def test_instantiation_must_reject_files_above_limit_size(self, tmp_path):
        fake_path = tmp_path / 'heavy_file.csv'
        limit_size = FileLoader.LIMIT_SIZE
        file_size = (limit_size * 1024**2) + 1

        with open(fake_path, 'wb') as f:
            f.seek(file_size)
            f.write(b'\0') 

        with pytest.raises(ValueError, match=f'File size exceeds the limit of {limit_size}MB'):
            FileLoader(file_path=str(fake_path))

    # 3.1 Instantiation (Sad Path - Empty Size)
    def test_instantiation_must_reject_empty_files(self, tmp_path):
        empty_path = Path(tmp_path / 'empty.csv')
        empty_path.touch()

        with pytest.raises(ValueError, match='The file is empty'):
            FileLoader(file_path=empty_path)

    # 4. Conversion (Happy Path)
    def test_extract_must_generate_dataframe(self, valid_loader):
        valid_loader.extract()
        
        df = valid_loader.get_df()
        assert df is not None
        assert not df.empty

    # 5. Conversion (Sad Path - Implementation)
    def test_extract_must_notify_and_reject_not_implemented_types(self, monkeypatch):
        fake_new_type = FileLoader.ACCEPTED_TYPES + ['.xml']
        monkeypatch.setattr(FileLoader, 'ACCEPTED_TYPES', fake_new_type)

        with pytest.raises(NotImplementedError, match='New format to convert .xml was not included in this method yet. Wait for updates or use a different version from the repository.'):
            FileLoader(file_path='tests/testing_files/cd_catalog.xml').extract()

    # 6. Getting DataFrame (Sad Path - Re)
    def test_get_df_must_start_and_reject_empty_not_converted_input(self, valid_loader):
        with pytest.raises(RuntimeError, match=r'The DataFrame has not yet been generated. Call the "extract\(\)" method first.'):
            valid_loader.get_df()
