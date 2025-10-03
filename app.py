import dash
from dash import dcc, html, dash_table
from dash.dependencies import Input, Output, State
import dash_bootstrap_components as dbc
from dash.exceptions import PreventUpdate

# Use Bootstrap for professional styling
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP], suppress_callback_exceptions=True)
app.title = "Odds Fair"

ALL_MARKETS = [
    "Home Win", "Draw", "Away Win",
    "Both Teams to Score - Yes", "Both Teams to Score - No",
    "Home Win or Draw", "Away Win or Draw", "Double Chance",
    "15 Min No Goal", "15 Min Goal", "Over 2.5", "Under 2.5"
]

# Custom CSS for clean, professional football theme
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
        <style>
            body { 
                background-color: #f8f9fa; 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                color: #212529;
            }
            [data-bs-theme="dark"] { 
                background-color: #121212; 
                color: #ffffff;
            }
            .header { 
                background: linear-gradient(135deg, #1e7e34, #155724); 
                color: white; 
                padding: 30px; 
                border-radius: 0 0 15px 15px; 
                margin-bottom: 30px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            [data-bs-theme="dark"] .header { 
                background: linear-gradient(135deg, #0d4621, #0a3015); 
            }
            .input-card { 
                background: white; 
                border: none;
                border-radius: 10px; 
                box-shadow: 0 2px 10px rgba(0,0,0,0.05); 
                margin-bottom: 20px;
                transition: box-shadow 0.3s ease;
            }
            [data-bs-theme="dark"] .input-card { 
                background: #1e1e1e; 
                box-shadow: 0 2px 10px rgba(255,255,255,0.05); 
            }
            .input-card:hover {
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            }
            [data-bs-theme="dark"] .input-card:hover {
                box-shadow: 0 4px 15px rgba(255,255,255,0.1);
            }
            .form-label {
                font-weight: 600;
                color: #495057;
                margin-bottom: 10px;
            }
            [data-bs-theme="dark"] .form-label {
                color: #adb5bd;
            }
            .btn-primary { 
                background: linear-gradient(135deg, #007bff, #0056b3); 
                border: none; 
                border-radius: 8px; 
                font-weight: 600; 
                padding: 12px 24px;
                transition: all 0.3s ease;
            }
            .btn-primary:hover { 
                background: linear-gradient(135deg, #0056b3, #004085); 
                transform: translateY(-1px);
                box-shadow: 0 4px 8px rgba(0,123,255,0.3);
            }
            .output-card { 
                background: white; 
                border: none;
                border-radius: 10px; 
                box-shadow: 0 2px 10px rgba(0,0,0,0.05); 
                margin-bottom: 20px;
                padding: 20px;
            }
            [data-bs-theme="dark"] .output-card { 
                background: #1e1e1e; 
                box-shadow: 0 2px 10px rgba(255,255,255,0.05); 
            }
            .accumulator-card { 
                background: linear-gradient(135deg, #28a745, #20c997); 
                color: white; 
                text-align: center;
            }
            .margin-card { 
                background: linear-gradient(135deg, #ffc107, #fd7e14); 
                color: #212529; 
                text-align: center;
            }
            [data-bs-theme="dark"] .margin-card { 
                color: #ffffff; 
            }
            .table-container { 
                background: white; 
                border-radius: 10px; 
                overflow: hidden; 
                box-shadow: 0 2px 10px rgba(0,0,0,0.05);
                margin-bottom: 20px;
            }
            [data-bs-theme="dark"] .table-container { 
                background: #1e1e1e; 
                box-shadow: 0 2px 10px rgba(255,255,255,0.05);
            }
            .table-header { 
                background: linear-gradient(135deg, #1e7e34, #155724); 
                color: white; 
                font-weight: 600; 
                text-align: center;
                padding: 15px;
            }
            [data-bs-theme="dark"] .table-header { 
                background: linear-gradient(135deg, #0d4621, #0a3015); 
            }
            .content {
                max-width: 1200px;
                margin: 0 auto;
                padding: 20px;
            }
            /* Dark theme for table */
            [data-bs-theme="dark"] .dash-spreadsheet-container {
                background-color: #1e1e1e;
            }
            [data-bs-theme="dark"] .dash-spreadsheet-inner table {
                background-color: #1e1e1e;
            }
            [data-bs-theme="dark"] .dash-spreadsheet-inner th {
                background-color: #0d4621 !important;
                color: #ffffff !important;
                border-color: #495057 !important;
            }
            [data-bs-theme="dark"] .dash-spreadsheet-inner td {
                background-color: #1e1e1e !important;
                color: #ffffff !important;
                border-color: #495057 !important;
            }
            [data-bs-theme="dark"] .dash-spreadsheet-inner tr:hover td {
                background-color: #2d2d2d !important;
            }
            /* Mobile Responsiveness */
            @media (max-width: 768px) {
                .content {
                    padding: 10px;
                }
                .header {
                    padding: 20px 15px;
                }
                .header h1 {
                    font-size: 2rem;
                    margin-bottom: 0;
                }
                .input-card {
                    margin-bottom: 15px;
                }
                .form-label {
                    font-size: 0.9rem;
                }
                .form-control {
                    font-size: 16px; /* Prevents zoom on iOS */
                }
                .btn-primary {
                    padding: 10px 20px;
                    font-size: 1rem;
                }
                .output-card {
                    padding: 15px;
                }
                .table-header {
                    padding: 10px;
                    font-size: 1.1rem;
                }
            }
            @media (max-width: 576px) {
                .content {
                    padding: 5px;
                }
                .header {
                    padding: 15px 10px;
                    border-radius: 0 0 10px 10px;
                }
                .header h1 {
                    font-size: 1.8rem;
                }
                .table-container {
                    margin-bottom: 15px;
                }
                .dash-spreadsheet-container {
                    overflow-x: auto;
                    -webkit-overflow-scrolling: touch;
                }
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

def rgb_to_hex(r, g, b):
    """Convert RGB floats (0-1) to hex color string."""
    return '#{:02x}{:02x}{:02x}'.format(int(r * 255), int(g * 255), int(b * 255))

app.layout = html.Div(className="content", children=[
    dbc.Row(
        [
            dbc.Col(
                html.H1("Odds Fair", 
                        className="mb-0", 
                        style={'fontWeight': '700', 'textShadow': '1px 1px 2px rgba(0,0,0,0.3)'}),
                width="auto",
                className="text-center flex-grow-1"
            ),
            dbc.Col(
                dbc.Button(
                    id='theme-toggle',
                    n_clicks=0,
                    children=[html.I(id='theme-toggle-icon', className="bi bi-moon", style={'fontSize': '1.5rem'})],
                    color="light",
                    style={'border': 'none', 'background': 'transparent', 'color': 'white', 'padding': '0'}
                ),
                width="auto",
                className="ms-auto"
            )
        ],
        className="header",
        style={'minHeight': '120px', 'alignItems': 'center'}
    ),

    # Inputs Section
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.Label("Select Markets:", className="form-label"),
                    dcc.Checklist(
                        id='market-selector',
                        options=[{"label": m, "value": m} for m in ALL_MARKETS],
                        value=["Home Win", "Draw", "Away Win"],
                        inline=False,
                        inputClassName="form-check-input me-2",
                        labelClassName="form-check-label"
                    )
                ])
            ], className="input-card")
        ], width=12, md=6),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.Label("Match Names (e.g., Liverpool vs Arsenal; Man Utd vs Chelsea):", className="form-label"),
                    dcc.Input(id='match-names', type='text', placeholder='Liverpool vs Arsenal; Man Utd vs Chelsea', 
                              className="form-control", style={'fontSize': '14px'})
                ])
            ], className="input-card")
        ], width=12, md=6)
    ]),

    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.Label("Bookmaker Odds (e.g., 2.0,3.33,5.0;1.8,4.0,4.5):", className="form-label"),
                    dcc.Input(id='probabilities', type='text', placeholder='2.0,3.33,5.0;1.8,4.0,4.5', 
                              className="form-control", style={'fontSize': '14px'})
                ])
            ], className="input-card")
        ], width=12, md=6),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.Label("Accumulator Selections (e.g., Home Win; Draw):", className="form-label"),
                    dcc.Input(id='accumulator-selection', type='text', placeholder='Home Win; Draw', 
                              className="form-control", style={'fontSize': '14px'})
                ])
            ], className="input-card")
        ], width=12, md=6)
    ]),

    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.Label("Model Probabilities (%, e.g., 45,30,25;55,20,25):", className="form-label"),
                    dcc.Input(id='model-probabilities', type='text', placeholder='45,30,25;55,20,25', 
                              className="form-control", style={'fontSize': '14px'})
                ])
            ], className="input-card")
        ], width=12, md=6),
        dbc.Col([], width=12, md=6)
    ]),

    dbc.Row([
        dbc.Col([
            dbc.Button("Calculate Fair Odds", id='calc-btn', n_clicks=0, color="primary", className="w-100")
        ], width=12, className="mb-4")
    ]),

    # Outputs
    html.Div(id='total-margin-output', className="output-card margin-card"),
    html.Div(id='accumulator-output', className="output-card accumulator-card"),

    # Table
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Fair Odds Analysis", className="table-header"),
                dbc.CardBody([
                    dash_table.DataTable(
                        id='fair-table',
                        columns=[
                            {"name": "Match", "id": "Match"},
                            {"name": "Market", "id": "Market"},
                            {"name": "Bookmaker Odds", "id": "BookOdds"},
                            {"name": "Implied Prob (%)", "id": "Bookmaker"},
                            {"name": "Fair Prob (%)", "id": "Fair"},
                            {"name": "Model Prob (%)", "id": "ModelProb"},
                            {"name": "EV", "id": "EV"},
                            {"name": "Margin (%)", "id": "Margin"},
                            {"name": "Fair Odds", "id": "DecimalOdds"}
                        ],
                        data=[],
                        style_cell={
                            'textAlign': 'center', 
                            'padding': '12px', 
                            'fontSize': '14px',
                            'fontWeight': '500',
                            'border': '1px solid #dee2e6'
                        },
                        style_header={
                            'backgroundColor': '#1e7e34', 
                            'color': 'white', 
                            'fontWeight': '600', 
                            'textAlign': 'center',
                            'padding': '15px'
                        },
                        style_data={
                            'backgroundColor': 'white',
                            'whiteSpace': 'normal',
                            'height': 'auto',
                            'lineHeight': '20px'
                        },
                        style_table={
                            'overflowX': 'auto'
                        },
                        style_data_conditional=[],
                        page_size=20,
                        sort_action="native",
                        filter_action="native",
                        export_format="csv"
                    )
                ])
            ], className="table-container")
        ], width=12)
    ]),

    dcc.Store(id='theme-store', data='light'),
    html.Div(id='dummy', style={'display': 'none'})
])

app.clientside_callback(
    '''
    function(theme) {
        document.body.setAttribute('data-bs-theme', theme);
        return window.dash_clientside.no_update;
    }
    ''',
    Output('dummy', 'children'),
    Input('theme-store', 'data')
)

@app.callback(
    [Output('theme-store', 'data'),
     Output('theme-toggle-icon', 'className')],
    Input('theme-toggle', 'n_clicks'),
    State('theme-store', 'data')
)
def toggle_theme(n_clicks, current_theme):
    if n_clicks == 0:
        raise PreventUpdate
    
    new_theme = 'dark' if current_theme == 'light' else 'light'
    icon_class = 'bi bi-sun-fill' if new_theme == 'dark' else 'bi bi-moon-fill'
    
    return new_theme, icon_class

@app.callback(
    [Output('fair-table', 'data'),
     Output('accumulator-output', 'children'),
     Output('total-margin-output', 'children'),
     Output('fair-table', 'style_data_conditional')],
    [Input('calc-btn', 'n_clicks'),
     Input('theme-store', 'data')],
    [State('market-selector', 'value'),
     State('match-names', 'value'),
     State('probabilities', 'value'),
     State('accumulator-selection', 'value'),
     State('model-probabilities', 'value')]
)
def calculate_fair_odds(n_clicks, theme_value, selected_markets, match_names_text, odds_text, accumulator_text_input, model_probs_text):
    ctx = dash.callback_context
    if not ctx.triggered:
        raise PreventUpdate
    trigger_id = ctx.triggered[0]['prop_id'].split('.')[0]
    if trigger_id == 'calc-btn' and n_clicks == 0:
        raise PreventUpdate
    
    current_theme = theme_value
    if not odds_text or not selected_markets or not accumulator_text_input or not match_names_text or not model_probs_text:
        return [], html.P("Please fill all inputs.", className="fs-5"), "", []
    
    try:
        # Determine if it's Double Chance market
        is_double_chance = set(selected_markets) == {"Home Win or Draw", "Away Win or Draw", "Double Chance"}
        target_sum = 200 if is_double_chance else 100
        target_model_sum = 200 if is_double_chance else 100
        
        table_data = []
        accumulator_odds = []
        acc_model_ps = []
        style_conditional = []
        total_margin_texts = []
        
        match_names = [m.strip() for m in match_names_text.split(";") if m.strip()]
        matches = [m.strip() for m in odds_text.split(";") if m.strip()]
        selections = [s.strip() for s in accumulator_text_input.split(";") if s.strip()]
        model_probs_list = [m.strip() for m in model_probs_text.split(";") if m.strip()]
        
        if len(match_names) != len(matches):
            return [], html.P("Number of match names must match number of odds sets.", className="fs-5"), "", []
        if len(matches) != len(selections):
            return [], html.P("Number of accumulator selections must match number of matches.", className="fs-5"), "", []
        if len(matches) != len(model_probs_list):
            return [], html.P("Number of model probability sets must match number of matches.", className="fs-5"), "", []
        
        for match_name, match, selection, match_model in zip(match_names, matches, selections, model_probs_list):
            odds = [float(o.strip()) for o in match.split(",")]
            percentages = [float(p.strip()) for p in match_model.split(",")]
            
            # Validation for model probabilities
            if len(percentages) != len(selected_markets):
                return [], html.P(f"Number of model probabilities for {match_name} must match number of selected markets.", className="fs-5"), "", []
            if any(p < 0 for p in percentages):
                return [], html.P(f"Model probabilities for {match_name} must be non-negative.", className="fs-5"), "", []
            prob_sum = sum(percentages)
            if abs(prob_sum - target_model_sum) > 0.01:
                return [], html.P(f"Model probabilities for {match_name} must sum to {target_model_sum}% (sum is {prob_sum:.2f}%).", className="fs-5"), "", []
            
            model_probs = [p / 100 for p in percentages]
            if len(odds) != len(selected_markets):
                return [], html.P(f"Number of odds for {match_name} must match number of selected markets.", className="fs-5"), "", []
            
            implied_probs = [(1 / o) * 100 for o in odds if o > 0]
            total_implied = sum(implied_probs)
            fair_probs = [ip / total_implied * target_sum for ip in implied_probs]
            fair_odds = [round(100 / fp, 3) if fp > 0 else 0 for fp in fair_probs]
            margins = [round(ip - fp, 2) for ip, fp in zip(implied_probs, fair_probs)]
            
            # Total bookmaker margin for the match
            match_total_margin = round(total_implied - target_sum, 2)
            total_margin_texts.append(f"{match_name}: {match_total_margin}%")
            
            # Find min and max margin for gradient scaling
            min_margin = min(margins)
            max_margin = max(margins)
            
            for i, (market, o, ip, fp, fo, m, model_p) in enumerate(zip(selected_markets, odds, implied_probs, fair_probs, fair_odds, margins, model_probs)):
                ev = model_p * (o - 1) - (1 - model_p)
                table_data.append({
                    "Match": match_name,
                    "Market": market,
                    "BookOdds": round(o, 3),
                    "Bookmaker": round(ip, 2),
                    "Fair": round(fp, 2),
                    "ModelProb": round(model_p * 100, 2),
                    "EV": round(ev, 3),
                    "Margin": m,
                    "DecimalOdds": round(fo, 3) if fo > 0 else "N/A"
                })
                
                # Highlight entire row for accumulator selection
                if market == selection:
                    if current_theme == 'dark':
                        highlight_bg = '#2e7d32'
                        highlight_color = 'white'
                        border_color = '#4caf50'
                    else:
                        highlight_bg = '#d4edda'
                        highlight_color = '#155724'
                        border_color = '#28a745'
                    style_conditional.append({
                        'if': {
                            'filter_query': f'{{Match}} = "{match_name}" and {{Market}} = "{market}"'
                        },
                        'backgroundColor': highlight_bg,
                        'color': highlight_color,
                        'fontWeight': '600',
                        'border': f'2px solid {border_color}'
                    })
                
                # Gradient coloring for margin column
                if max_margin != min_margin:
                    norm = (m - min_margin) / (max_margin - min_margin)
                else:
                    norm = 0
                # Gradient from green (low margin) to red (high margin)
                if current_theme == 'light':
                    r = 0.4 + 0.6 * norm
                    g = 0.8 - 0.6 * norm
                    b_val = 0.4
                    text_color = 'white' if norm > 0.5 else 'black'
                else:
                    r = 0.0 + 1.0 * norm
                    g = 0.8 - 0.8 * norm
                    b_val = 0.0
                    text_color = 'white'
                gradient_color = rgb_to_hex(r, g, b_val)
                style_conditional.append({
                    'if': {
                        'filter_query': f'{{Match}} = "{match_name}" and {{Market}} = "{market}"',
                        'column_id': 'Margin'
                    },
                    'backgroundColor': gradient_color,
                    'color': text_color,
                    'fontWeight': '600'
                })
                
                # Coloring for EV column
                if current_theme == 'light':
                    if ev > 0:
                        ev_bg = '#d4edda'
                        ev_color = '#155724'
                    else:
                        ev_bg = '#f8d7da'
                        ev_color = '#721c24'
                else:
                    if ev > 0:
                        ev_bg = '#2e7d32'
                        ev_color = 'white'
                    else:
                        ev_bg = '#d32f2f'
                        ev_color = 'white'
                style_conditional.append({
                    'if': {
                        'filter_query': f'{{Match}} = "{match_name}" and {{Market}} = "{market}"',
                        'column_id': 'EV'
                    },
                    'backgroundColor': ev_bg,
                    'color': ev_color,
                    'fontWeight': '600'
                })
            
            if selection in selected_markets:
                sel_index = selected_markets.index(selection)
                acc_odd = fair_odds[sel_index]
                sel_model_p = model_probs[sel_index]
                if acc_odd > 0 and sel_model_p > 0:
                    accumulator_odds.append(acc_odd)
                    acc_model_ps.append(sel_model_p)
                else:
                    return [], html.P(f"Selected outcome has zero fair probability or model prob for {match_name}.", className="fs-5"), "", []
            else:
                return [], html.P(f"Invalid accumulator selection '{selection}' for {match_name}.", className="fs-5"), "", []
        
        if not accumulator_odds:
            return table_data, html.P("No valid accumulator odds.", className="fs-5"), html.Div([
                html.H5("📊 Bookmaker Margins", className="mb-2 fw-bold"),
                html.P(" | ".join(total_margin_texts), className="mb-0 fst-italic fs-6")
            ], className="text-center"), style_conditional
        
        combined_odds = 1
        for odd in accumulator_odds:
            combined_odds *= odd
        combined_odds = round(combined_odds, 3)
        
        joint_p = 1
        for p in acc_model_ps:
            joint_p *= p
        combined_ev = joint_p * (combined_odds - 1) - (1 - joint_p)
        combined_ev = round(combined_ev, 3)
        
        accumulator_text = html.Div([
            html.H4("🔥 Combined Fair Odds (Accumulator)", className="mb-2 fw-bold"),
            html.H2(f"{combined_odds}", className="mb-2"),
            html.H5(f"EV: {combined_ev}", className="mb-0")
        ], className="text-center")
        
        total_margin_text = html.Div([
            html.H5("📊 Bookmaker Margins", className="mb-3 fw-bold"),
            html.P(" | ".join(total_margin_texts), className="mb-0 fst-italic fs-6")
        ], className="text-center")
        
        return table_data, accumulator_text, total_margin_text, style_conditional
    
    except ValueError:
        return [], html.P("Invalid input. Enter decimal odds and percentage probabilities separated by commas.", className="fs-5"), "", []
    except Exception as e:
        return [], html.P(f"Error: {str(e)}", className="fs-5"), "", []

# For deployment with Gunicorn
server = app.server

if __name__ == '__main__':
    app.run_server(debug=True)