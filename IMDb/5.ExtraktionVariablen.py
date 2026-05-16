import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import KFold
import category_encoders as ce

"""
Diese Datei '5.ExtraktionVariablen.py' werden vorhandene Variablen transformiert und neue Variablen hinzugefügt.

Ablauf:
    1.  Einlesen des Datasets 'imdb3.csv' und in 'data' setzen
    2.  Relevante Variablen auswählen und erneut in 'data' setzen
    3.  NaN-Werte in 'directors' und 'writers' werden erneut auf 'unknown' gesetzt, um sicher zu stellen, dass es keine 
        NaN-Werte gibt.
    4.  Neue Variable hinzufügen, in der Logarithmische Transformation von 'numVotes' reingeschrieben wird
    5.  Neue Variable hinzufügen, die Votes pro Laufzeitminute reingeschrieben wird
    6.  Neue Variable hinzufügen, die die Interaktion von Jahr und Laufzeit reingeschrieben wird
    7.  Neue Variable hinzufügen, wo die Wurzel-Transformation von 'runtimeMinutes' reingeschrieben wird
    8.  Neue Variable hinzufügen, wo das Alter eines Film reingeschrieben wird
    9.  Zwei neue Variablen, wo die Anzahl der Filme pro Regisseur/Drehbuchautor reingeschrieben wird
    10. Label-Encoding für 'directors' und 'writers' verwendet 
    11. Die Spalte 'genres' wird mit OneHotEncoding getrennt, um alle Genres eines Filmes behandeln zu können.
    12. Mit Target-Encoding werden von den 'directors' und 'writers' die IDs zu zahlen umgewandelt. In dem Falle durch die
        Durchschnittsbewertung eines Regisseur/Drehbuchautor. Im Anschluss wird die Cross-Validation angewendet, um sicher 
        zu gehen, dass es nur aus den Trainingsdaten berechnet wird, nicht aus den Testdaten.
    13. Skalierung von numerischen Werte, um sie im gleichen Wertebereich zu haben.
    14. Diese Änderung in 'imdb4.csv' gespeichert.
"""

data = pd.read_csv("imdb3.csv", encoding='utf-8', low_memory=False)

data = data[['averageRating', 'numVotes', 'runtimeMinutes', 'genres', 'startYear',
             'primaryTitle', 'directors', 'writers']]


data.fillna({'directors': 'unknown', 'writers': 'unknown'}, inplace=True)

data['log_numVotes'] = np.log1p(data['numVotes'])  # Log-Transformation für numVotes
data['votes_per_runtime'] = data['numVotes'] / data['runtimeMinutes']  # Votes pro Laufzeitminute
data['year_runtime_interaction'] = data['startYear'] * data['runtimeMinutes']  # Interaktion von Jahr & Laufzeit
data['sqrt_runtimeMinutes'] = np.sqrt(data['runtimeMinutes'])  # Wurzel-Transformation
data['movie_age'] = 2025 - data['startYear']  # Alter des Films
data['num_films_by_director'] = data.groupby('directors')['primaryTitle'].transform('count').fillna(0) # Anzahl der Filme pro Regisseur
data['num_films_by_writer'] = data.groupby('writers')['primaryTitle'].transform('count').fillna(0) # Anzahl der Filme pro Drehbuchautor

data['directors'] = data['directors'].astype('category').cat.codes
data['writers'] = data['writers'].astype('category').cat.codes

genres_split = data['genres'].str.get_dummies(sep=',')
data = pd.concat([data, genres_split], axis=1)

kf = KFold(n_splits=5, shuffle=True, random_state=42)
for col in ['directors', 'writers']:
    encoded_values = np.empty(len(data))

    for train_idx, test_idx in kf.split(data):
        train_data, test_data = data.iloc[train_idx], data.iloc[test_idx]
        encoder = ce.TargetEncoder(cols=[col], smoothing=10).fit(train_data[col], train_data['averageRating'])
        encoded_values[test_idx] = encoder.transform(test_data[col])[col].values

    data[f'{col}_encoded'] = encoded_values

scaler = StandardScaler()
numeric_features = ['numVotes', 'runtimeMinutes', 'startYear', 'log_numVotes',
                    'votes_per_runtime', 'year_runtime_interaction',
                    'sqrt_runtimeMinutes', 'movie_age', 'num_films_by_director',
                    'num_films_by_writer']
data[numeric_features] = scaler.fit_transform(data[numeric_features])

data.to_csv("imdb4.csv", index=False)
