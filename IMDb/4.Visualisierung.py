import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import textwrap

"""
Diese Datei '4.Visualisierung.py' werden die verschiedene Eigenschaften und Muster vom Dataset visualisiert.

Ablauf:
    1.  Einlesen vom Dataset und in 'data' setzen
    2.  Mit pyplot die Häufigkeit der Genres anzeigen lassen
    3.  Durchschnittliche Bewertung nach Genre berechnen und anzeigen lassen
    4.  Anzahl der non-adult und adult Titel zählen und anzeigen lassen
    5.  Durchschnittliche Filmlänge nach Jahr anzeigen lassen
    6.  Anzahl der Filme pro Jahr anzeigen lassen
    7.  Heatmap zu runtimeMinutes, averageRating und numVotes anzeigen lassen
    8.  Top 10 Filme anzeigen lassen
"""

data = pd.read_csv('imdb3.csv', encoding='utf-8')

# Häufigkeit der Genres
data['genres'] = data['genres'].str.split(',')
genres_exploded = data.explode('genres')
genre_counts = genres_exploded['genres'].value_counts()
plt.figure(figsize=(12, 8))
genre_counts.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Häufigkeit der Genres')
plt.xlabel('Genre')
plt.ylabel('Anzahl Filme')
plt.xticks(rotation=45)
plt.show()

# Durchschnittliche Bewertung nach Genre berechnen
avg_rating_by_genre = genres_exploded.groupby('genres')['averageRating'].mean()
plt.figure(figsize=(12, 8))
avg_rating_by_genre.plot(kind='bar', color='lightgreen', edgecolor='black')
plt.title('Durchschnittliche Bewertungen nach Genre')
plt.xlabel('Durchschnittliche Bewertung')
plt.ylabel('Genre')
plt.xticks(rotation=45)
plt.show()

# Anzahl der non-adult und adult Titel zählen
is_adult_counts = data['isAdult'].value_counts()
labels = ['Non-Adult', 'Adult']
sizes = is_adult_counts
colors = ['lightblue', 'lightcoral']
plt.figure(figsize=(7, 7))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90, colors=colors, wedgeprops={'edgecolor': 'black'})
plt.title('Verteilung der Adult-Titel (isAdult)')
plt.show()

# Durchschnittliche Filmlänge nach Jahr
avg_runtime_per_year = data.groupby('startYear')['runtimeMinutes'].mean()
avg_runtime_per_year.plot(kind='line', figsize=(12, 6), color='mediumblue')
plt.title('Durchschnittliche Filmlänge nach Jahr')
plt.xlabel('Erscheinungsjahr')
plt.ylabel('Durchschnittliche Filmlänge (Minuten)')
plt.grid(True)
plt.show()

# Anzahl der Filme pro Jahr
num_movies_per_year = data.groupby('startYear')['tconst'].count()
plt.figure(figsize=(12, 6))
num_movies_per_year.plot(kind='bar', color='skyblue')
plt.title('Anzahl der Filme pro Jahr')
plt.xlabel('Jahr')
plt.ylabel('Anzahl Filme')
plt.xticks(ticks=range(0, len(num_movies_per_year), 10), labels=num_movies_per_year.index[::10], rotation=45)
plt.grid(True)
plt.show()

# Heatmap zu runtimeMinutes, averageRating und numVotes
numerical_data = data[['runtimeMinutes', 'averageRating', 'numVotes']]
correlation_matrix = numerical_data.corr()
plt.figure(figsize=(8, 6))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=1)
plt.title('Korrelationsmatrix der numerischen Werte')
plt.show()

# Top 10 Filme
data['weightedRating'] = data['averageRating'] * data['numVotes']
top_10_movies = data[['primaryTitle', 'averageRating', 'numVotes', 'weightedRating']] \
    .sort_values(by='weightedRating', ascending=False).head(10)
top_10_movies['primaryTitle'] = top_10_movies['primaryTitle'].apply(lambda x: '\n'.join(textwrap.wrap(x, width=15)))
plt.figure(figsize=(12, 6))
top_10_movies.plot(kind='bar', x='primaryTitle', y='weightedRating', color='orange', legend=False)
plt.title('Top 10 Filme nach gewichteter Bewertung (averageRating * numVotes)')
plt.xlabel('Filmtitel')
plt.ylabel('Gewichtete Bewertung')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
