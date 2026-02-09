from dash import dash_table, dcc, html


# local imports
import ids

column1 = [
    html.Div(
        dcc.Upload(
            html.Div([
                "Drag-n-Drop or ", 
                html.A("Select file")
            ]),
            id=ids.UPLOAD,
            multiple=True,  # Allow multiple file upload
        ), 
        style={
            "borderRadius": "5px",
            "borderStyle": "dashed",
            "borderWidth": "1px", 
            "height": "50px",
            "lineHeight": "50px",
            "textAlign": "center",
            "width": "100%", 
        }
    ),
    html.Div(
        dash_table.DataTable(
            id = ids.DATA_TABLE,
            columns=(
                {"name": "ID", "id": "id", "editable": False},
                {"name": "Color", "id": "id", "editable": True}
            ),
            row_selectable="multi",
        ),
        style={
            "marginTop": "5px",
            "width": "100%",
        }
    )
]


column2 = [
    html.Div(
        dcc.Graph(style={"height": "100%"}),
        style={"flex-grow": 1, "height": "90vh"},
    ),
    html.Div(
        [
            html.Div(dcc.Dropdown(
                id=ids.X_AXIS,
                placeholder="x-axis",
            ), style={"flex": 1}),
            html.Div(dcc.Dropdown(
                id=ids.Y_AXIS,
                placeholder="y-axis",
            ), style={"flex": 1}),
            html.Div(dcc.Dropdown(
                id=ids.Z_AXIS,
                placeholder="z-axis",
            ), style={"flex": 1}),
        ],
        style={
            "display": "flex", 
            "flexDirection": "row", 
        },
    ),
]
