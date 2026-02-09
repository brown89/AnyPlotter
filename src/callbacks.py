from dash import callback, Output, Input, State


# Local imports
import ids
from src.helper import parse_content



def register_callbacks(app):
    @callback(
        Output(ids.FILE_STORE, "data"),
        Input(ids.UPLOAD, "contents"),
        State(ids.UPLOAD, "filename"),
        State(ids.FILE_STORE, "data"),
    )
    def update_table(contents:list, names:list, store:list):

        if contents:
            # update store
            pass

        return store
