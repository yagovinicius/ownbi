from ownbi.pipeline.data_pipe import DataPipe
from unittest.mock import call

class TestDataPipe:
    '''
    DataPipe Test | BACKLOG

    // Loader
    1. Load in a correct order a fully treated file and return df
    '''

    def test_load_must_return_fully_treated_df_in_right_order(self, mocker):

        # mocking DataLoader
        mock_loader = mocker.MagicMock()
        mock_loader.extract.return_value = mock_loader # extract -> return self
        mock_loader.get_df.return_value = 'fake_df' # get_df -> return self.df

        # run
        pipe = DataPipe(loader=mock_loader)
        result = pipe.load()

        # assert
        mock_loader.assert_has_calls([call.extract(), call.get_df()], any_order=False)
        assert result == 'fake_df'
