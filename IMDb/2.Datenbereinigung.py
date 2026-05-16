import pandas as pd
import numpy as np

"""
Diese Datei '2.Datenbereinigung.py' bereinigt das Dataset nach Ausreißer und inkonsistente Daten.

Ablauf:
    1.  Das Dataset wird eingelesen und auf 'data' gesetzt. Mit encoding='utf-8' wird sichergestellt, dass auch Sonderzeichen
        codiert werden und da es gemischte Datentypen in den Spalten gibt muss man low_memory=False machen.
    2.  Die Null-Werte im Dataset wurden als \\N gesetzt und um diese zu entfernen, wird die auf NaN gesetzt. Mit inplace=True
        wird es direkt angewandt, ohne eine Kopie davon zu erstellen.
    3.  Die NaN-Werte in 'directors' und 'writers' werden auf 'unknown' gesetzt, um später mit ihnen bei der Extraktion der
        Variablen, arbeiten zu können.
    4.  Die NaN-Werte in den relevanten Spalten werden entfernt und in die Variable 'data_cleaned' gesetzt.
    5.  In die Variable 'remove_genres' werden alle Genres die entfernt werden soll gespeichert und dann str.contains wird
        überprüft, ob diese Genres in der Spalte enthalten ist, um diese zu entfernen.
    6.  Die Bereinigung der inkonsistente Daten wird zwischen gespeichert in die csv-Datei 'imdb2.csv'
    7.  Die zwischengespeicherte Dataset wird eingelesen und in 'data' gesetzt.
    8.  Es werden manuelle Ausreißer mit einem Minimum und Maximum gesetzt.
    9.  Mit 'filtered_data' bleiben alle Daten, die die Ausreißer kriterien erfüllen.
    10. Dieses Ergebnis wird in die csv-Datei 'imdb3.csv' gespeichert.
"""
data = pd.read_csv('imdb1.csv', encoding='utf-8', low_memory=False)

data.replace("\\N", np.nan, inplace=True)
data[['directors', 'writers']] = data[['directors', 'writers']].fillna('unknown')
data_cleaned = data.dropna(subset=['averageRating', 'numVotes', 'genres', 'runtimeMinutes', 'startYear', 'directors', 'writers'])
remove_genres = ['Film-Noir', 'News', 'Reality-TV', 'Talk-Show', 'Game-Show']
data_cleaned = data_cleaned[~data_cleaned['genres'].str.contains('|'.join(remove_genres))]

data_cleaned.to_csv('imdb2.csv', index=False, encoding='utf-8')


data = pd.read_csv('imdb2.csv', encoding='utf-8', low_memory=False)

MIN_RATING = 2.0
MAX_RATING = 9.5
MIN_VOTES = 200
MAX_VOTES = 5000000
MIN_RUNTIME = 30
MAX_RUNTIME = 240
MIN_YEAR = 1900

filtered_data = data[
    (data['averageRating'] >= MIN_RATING) & (data['averageRating'] <= MAX_RATING) &
    (data['numVotes'] >= MIN_VOTES) & (data['numVotes'] <= MAX_VOTES) &
    (data['runtimeMinutes'] >= MIN_RUNTIME) & (data['runtimeMinutes'] <= MAX_RUNTIME) &
    (data['startYear'] >= MIN_YEAR)
]

filtered_data.to_csv('imdb3.csv', index=False, encoding='utf-8')
