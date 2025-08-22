# app.py
import pandas as pd
from dash import Dash, dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

# Load and preprocess dataset
df = pd.read_csv("MUPC_Shipwreck_Locations_2020_view_-5179339906037541070.csv")

# Ensure numeric columns
df['Depth'] = pd.to_numeric(df['Depth'], errors='coerce')
df['LostYR'] = pd.to_numeric(df['LostYR'], errors='coerce')

# Clean categorical columns
df['VesselType'] = df['VesselType'].str.strip().fillna("Unknown")
df['LossType'] = df['LossType'].str.strip().str.capitalize().fillna("Unknown")
df['Lake'] = df['Lake'].str.strip().fillna("Unknown")
df['LongitudeDecimalDegrees'] = df['LongitudeDecimalDegrees'].apply(
    lambda x: -abs(x) if pd.notnull(x) else x
)

app = Dash(__name__)
app.title = "Lake Michigan Shipwreck Explorer"

# Layout
app.layout = html.Div([
    html.H1("Lake Michigan Shipwreck Explorer", style={'textAlign': 'center'}),

    html.P(
        "Explore shipwrecks in Lake Michigan through interactive visualizations. "
        "Filter by vessel type and loss type with the default being all, year range with the slider, and select one or more lake(s) to discover trends, "
        "locations, and depths of historical shipwrecks.",
        style={'textAlign': 'center', 'fontSize': 16, 'color': '#333'}
    ),

    html.Div([
        html.Label("Select Vessel Type:"),
        dcc.Dropdown(
            id='vessel-dropdown',
            options=[{'label': 'All', 'value': 'All'}] + 
                    [{'label': vt, 'value': vt} for vt in sorted(df['VesselType'].unique())],
            multi=True,
            value=['All']  # Default to All
        ),
    ], style={'width': '48%', 'display': 'inline-block', 'verticalAlign': 'top'}),

    html.Div([
        html.Label("Select Loss Type:"),
        dcc.Dropdown(
            id='loss-dropdown',
            options=[{'label': 'All', 'value': 'All'}] + 
                    [{'label': lt, 'value': lt} for lt in sorted(df['LossType'].unique())],
            multi=True,
            value=['All']  # Default to All
        ),
    ], style={'width': '48%', 'display': 'inline-block', 'marginLeft': '4%'}),

    html.Div([
        html.Label("Select Year Range:"),
        dcc.RangeSlider(
            id='year-slider',
            min=int(df['LostYR'].min()),
            max=int(df['LostYR'].max()),
            step=1,
            value=[int(df['LostYR'].min()), int(df['LostYR'].max())],
            marks={int(y): str(int(y)) for y in range(int(df['LostYR'].min()), int(df['LostYR'].max())+1, 10)}
        ),
    ], style={'marginTop': '20px'}),

    html.Div([
        html.Label("Select Lake:"),
        dcc.Checklist(
            id='lake-checklist',
            options=[{'label': lake, 'value': lake} for lake in sorted(df['Lake'].unique())],
            value=['Michigan'], # Default to Michigan
            inline=True
        )
    ], style={'marginTop': '20px'}),

    html.Hr(),

    html.H2("Shipwrecks Over Time"),
    dcc.Graph(id='wrecks-time-chart'),

    html.H2("Vessel Types"),
    dcc.Graph(id='vessel-type-chart'),

    html.H2("Shipwreck Locations (Colored by Depth)"),
    dcc.Graph(id='wreck-map', style={'height': '700px'}),

], style={'width': '90%', 'margin': 'auto'})

@app.callback(
    [Output('wrecks-time-chart', 'figure'),
     Output('vessel-type-chart', 'figure'),
     Output('wreck-map', 'figure')],
    [Input('vessel-dropdown', 'value'),
     Input('loss-dropdown', 'value'),
     Input('year-slider', 'value'),
     Input('lake-checklist', 'value')]
)
def update_charts(selected_vessels, selected_losses, year_range, selected_lakes):
    dff = df.copy()

    # Filter by VesselType
    if selected_vessels and 'All' not in selected_vessels:
        dff = dff[dff['VesselType'].isin(selected_vessels)]

    # Filter by LossType
    if selected_losses and 'All' not in selected_losses:
        dff = dff[dff['LossType'].isin(selected_losses)]

    # Filter by Year
    dff = dff[(dff['LostYR'] >= year_range[0]) & (dff['LostYR'] <= year_range[1])]

    # Filter by Lake
    if selected_lakes:
        dff = dff[dff['Lake'].isin(selected_lakes)]

    # Shipwrecks over time
    fig_time = px.histogram(
        dff, x='LostYR', nbins=30, title='Shipwrecks Over Time',
        labels={'LostYR': 'Year of Loss', 'count': 'Number of Shipwrecks'},
        color_discrete_sequence=['#003366']
    )

    # Vessel types
    vessel_counts = dff['VesselType'].value_counts().reset_index()
    vessel_counts.columns = ['VesselType', 'Count']
    fig_vessel = px.bar(
        vessel_counts, x='Count', y='VesselType', orientation='h',
        title='Shipwrecks by Vessel Type', labels={'Count': 'Number of Shipwrecks', 'VesselType': 'Vessel Type'},
        color_discrete_sequence=['#003366']
    )

    # Map
    fig_map = px.scatter_map(
        dff,
        lat='LatitudeDecimalDegrees',
        lon='LongitudeDecimalDegrees',
        color='Depth',
        color_continuous_scale='Viridis_r',
        zoom=5,
        hover_name='Vessel',
        hover_data={'Depth': True, 'LossType': True, 'LatitudeDecimalDegrees': False, 'LongitudeDecimalDegrees': False},
        title='Shipwreck Locations Colored by Depth',
    )

    fig_map.update_traces(marker=dict(colorscale='Viridis_r'))
    fig_map.update_layout(coloraxis_colorbar=dict(title='Depth (ft)'))


    return fig_time, fig_vessel, fig_map


# Run the app
if __name__ == '__main__':
    app.run()