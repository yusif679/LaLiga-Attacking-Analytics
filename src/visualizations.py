"""Reusable Plotly charts for attacking performance."""
import plotly.express as px
import plotly.graph_objects as go
from analysis import load_seasons, attacking_metrics, player_trends, TREND_METRICS


def plot_player_trends(data, metric_label, seasons):
    """Draw one line per player; never connect missing season values."""
    metric = TREND_METRICS[metric_label]
    fig = go.Figure()
    for player_id, group in data.groupby('id', sort=False):
        group = group.sort_values('season')
        fig.add_trace(go.Scatter(
            x=group['season'], y=group[metric],
            name=group['player_name'].iloc[0], mode='lines+markers',
            connectgaps=False, customdata=group[['team_title', 'time']].to_numpy(),
            hovertemplate='%{x}<br>Value: %{y:.2f}<br>Club: %{customdata[0]}<br>Minutes: %{customdata[1]:.0f}<extra>%{fullData.name}</extra>'
        ))
    fig.update_layout(height=520, xaxis_title='Season', yaxis_title=metric_label,
                      hovermode='closest', legend_title_text='Player')
    fig.update_xaxes(type='category', categoryorder='array', categoryarray=sorted(seasons))
    fig.update_yaxes(rangemode='tozero')
    return fig


def plot_top_forwards(players, season):
    """Standalone version of the original goals-per-90 bar chart."""
    forwards = attacking_metrics(players[(players['season'] == season) & players['position'].str.contains('F', na=False) & (players['time'] >= 900)])
    fig = px.bar(forwards.nlargest(10, 'goals_per_90'), x='goals_per_90', y='player_name', orientation='h', title=f'Top 10 La Liga Forwards ({season})', hover_data=['team_title', 'goals', 'time'])
    fig.update_layout(yaxis={'categoryorder': 'total ascending'}, height=550)
    return fig


if __name__ == '__main__':
    players, _ = load_seasons()
    plot_top_forwards(players, '15-16').show()
