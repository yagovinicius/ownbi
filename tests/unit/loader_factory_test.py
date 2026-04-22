from ownbi.input.loader_factory import LoaderFactory
import pytest

class TestLoaderFactory:
    '''
    DataFactory Test | Backlog

    // Loader (Happy Path)
    1.1 Identify the right loader by "source_type"
    1.2 Send the necessary params to the loader from "**kwargs"
    1.3 Create an object
    1.4 Return the object

    // Loader (Sad Path)
    1. Reject wrong source types (raises TypeError)
    1. Reject not implemented source_type (raises NotImplemented)
    '''

    # loader (Happy Path - FileLoader)
    def test_loader_factory_create_an_object_based_on_params_source_type_and_kwargs(self, mocker):
        mock_file_loader_class = mocker.patch('ownbi.input.loader_factory.FileLoader')
        
        fake_kwargs = {'file_path': 'fake.csv'}
        result = LoaderFactory.create(source_type='file', **fake_kwargs)

        mock_file_loader_class.assert_called_once_with(file_path='fake.csv')

        assert result == mock_file_loader_class.return_value

    # loader (Sad Path - SqlLoader - temporary)
    def test_loader_factory_reject_create_with_not_implemented_error_sqloader(self):

        fake_kwargs = {'fake_key': 'fake_value'}

        with pytest.raises(NotImplementedError, match='We are working on it...'):
            LoaderFactory.create(source_type='sql', **fake_kwargs)
    
    # loader (Sad Path - APILoader - temporary)
    def test_loader_factory_reject_create_with_not_implemented_error_apiloader(self):

        fake_kwargs = {'fake_key': 'fake_value'}

        with pytest.raises(NotImplementedError, match='We are working on it...'):
            LoaderFactory.create(source_type='api', **fake_kwargs)
