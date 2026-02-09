from dash import Dash, html
import dash_bootstrap_components as dbc


# Local imports
from src.layouts import column1, column2


app = Dash()  # external_stylesheets=[dbc.themes.BOOTSTRAP])

# Requires Dash 2.17.0 or later
app.layout = html.Div(
    [
        html.Div(
            children=column1,
            style={
                "borderWidth": "2px",
                "borderRadius": "10px",
                "borderStyle": "solid",
                "height": "95vh",
                "margin": "5px",
                "padding": "5px", 
                "width": "300px",
            }
        ),
        html.Div(
            children=column2, 
            style={
                "borderWidth": "2px",
                "borderRadius": "10px",
                "borderStyle": "solid",
                'flex': 1,
                "height": "95vh",
                "margin": "5px",
                'padding': "5px", 
            }
        ),
    ],
    style={'display': 'flex', 'flexDirection': 'row'}
)



if __name__ == '__main__':
    app.run(debug=True)