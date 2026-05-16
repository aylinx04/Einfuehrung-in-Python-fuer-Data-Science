import pandas as pd

"""
Diese Datei '3.DatenExploration.py' werden die Eigenschaften des Dataset analysiert.

Ablauf:
    Es wird das aktuelle bereinigte Dataset eingelesen und mit den Pandas Funktionen werden Statistiken, Mittelwert,
    Median, Standardabweichung, Speicherverteilung und Korrelationsmatrix angezeigt.
"""

data = pd.read_csv("imdb3.csv", encoding='utf-8', low_memory=False)

print("Die ersten 5 Zeilen von dem bereinigten Dataset:\n", data.head())
print("\nStatistiken zu numerischen Spalten:\n", data.describe())
print("\nSpeicherverteilung von den Spalten:\n", data.memory_usage(deep=True))
print("\nAnzahl an Zeilen und Spalten des Datasets:\n", data.shape)
print("\nInformation zu Spalten und Datentypen:\n", data.info(memory_usage='deep'))

print("\nDurchschnitt der Bewertungen:\n", data['averageRating'].mean())
print("\nDurchschnitt der Votes:\n", data['numVotes'].mean())
print("\nMedian der Bewertungen:\n", data['averageRating'].median())
print("\nMedian der Votes:\n", data['numVotes'].median())
print("\nStandardabweichung der Bewertungen:\n", data['averageRating'].std())
print("\nStandardabweichung der Votes:\n", data['numVotes'].std())

print("\nDurchschnitts-Bewertung pro Jahr:\n", data.groupby('startYear')['averageRating'].mean())

correlation_matrix = data[['averageRating', 'numVotes', 'runtimeMinutes']].corr()
print("\nKorrelationsmatrix:\n", correlation_matrix)
