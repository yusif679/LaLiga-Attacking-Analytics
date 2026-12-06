"""Data loading and attacking performance calculations."""
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / 'data'

TREND_METRICS = {
    'Goals': 'goals', 'Expected goals (xG)': 'xG',
    'Assists': 'assists', 'Expected assists (xA)': 'xA',
    'Shots': 'shots', 'Key passes': 'key_passes',
    'Goals per 90': 'goals_per_90', 'xG per 90': 'xg_per_90',
}


def load_seasons(data_dir=DATA_DIR):
    """Combine CSV files and label each row with its season."""
    def load_group(prefix):
        frames = []
        for file in sorted(Path(data_dir).glob(f'{prefix}_la_liga_*.csv')):
            frame = pd.read_csv(file)
            frame['season'] = file.stem.split('_')[-1]
            frames.append(frame)
        if not frames:
            raise FileNotFoundError(f'No {prefix} CSV files in {data_dir}')
        return pd.concat(frames, ignore_index=True)
    return load_group('players'), load_group('shots')


def attacking_metrics(players):
    """Calculate per-90 rates; zero minutes produce missing values."""
    result = players.copy()
    minutes = result['time'].where(result['time'] > 0)
    result['goals_per_90'] = result['goals'] / minutes * 90
    result['xg_per_90'] = result['xG'] / minutes * 90
    result['goals_minus_xg'] = result['goals'] - result['xG']
    return result


def player_trends(players, player_ids, seasons):
    """Keep one row per selected player and season, including missing seasons."""
    selected = attacking_metrics(players[players['id'].isin(player_ids)].copy())
    names = selected.drop_duplicates('id').set_index('id')['player_name']
    grid = pd.MultiIndex.from_product([player_ids, sorted(seasons)], names=['id', 'season'])
    result = selected.set_index(['id', 'season']).reindex(grid).reset_index()
    result['player_name'] = result['id'].map(names)
    return result


if __name__ == '__main__':
    # Inspect the datasets and rank qualified forwards separately by season.
    players, shots = load_seasons()
    print('Dataset dimensions:', players.shape, shots.shape)
    print('Player records by season:\n', players.groupby('season').size())
    print('Shot records by season:\n', shots.groupby('season').size())
    print('Missing player values:\n', players.isna().sum())
    print('Missing shot values:\n', shots.isna().sum())
    forwards = attacking_metrics(players[players['position'].str.contains('F', na=False) & (players['time'] >= 900)])
    for season, group in forwards.groupby('season'):
        print('\nTop 10 forwards:', season)
        print(group.nlargest(10, 'goals_per_90')[['player_name', 'team_title', 'goals_per_90']].round(2).to_string(index=False))
