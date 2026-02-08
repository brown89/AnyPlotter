from dash import Dash, dash_table, dcc, html
import dash_bootstrap_components as dbc


# Local imports
import ids


app = Dash()  # external_stylesheets=[dbc.themes.BOOTSTRAP])

# Requires Dash 2.17.0 or later
app.layout = html.Div(
    [
        html.Div(
            [
                html.Div(
                    dcc.Upload(
                        html.Div([
                            "Drag-n-Drop or ", 
                            html.A("Select file")
                        ]),
                        id=ids.UPLOAD,
                        # Allow multiple file upload
                        multiple=True,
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
            ],
            style={
                "padding": "5px", 
                "width": "300px",
                "borderWidth": "2px",
                "borderRadius": "10px",
                "borderStyle": "solid",
                "margin": "5px",
                "height": "99vh",
            }
        ),
        html.Div([
            dcc.Graph(style={"height": "90vh"}),
        ], style={'padding': 10, 'flex': 1}),
    ],
    style={'display': 'flex', 'flexDirection': 'row'}
)



if __name__ == '__main__':
    app.run(debug=True)