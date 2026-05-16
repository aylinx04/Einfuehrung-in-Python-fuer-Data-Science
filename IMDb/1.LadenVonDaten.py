import pandas as pd

"""
Diese Datei '1.LadenVonDaten.py' liest die offiziellen Datasets ein und merged sie zu einem zusammengesetzen Dataset.

Ablauf:
    1.  Die Datei 'title.basics.tsv.gz' wird eingelesen und in die Variable 'title_basics' gesetzt. Mit sep='\t' wird 
        Pandas mitgeteilt, dass es sich um eine tsv-Datei handelt und dadurch das Trennzeichen der Attribute ein Backlash
        ist. Da es in den Spalten gemischte Datentypen gibt, wird es auf 'low_memory=False' gesetzt.
    2.  Aus der Spalte 'titleType' werden nur die Filme raus gefiltert.
    3.  Die Spalten 'endYear', 'titleType' und 'originalTitle' werden im Anschluss entfernt, da sie keine relevanz für 
        das Dataset haben.
    4.  Wie im ersten Schritt beschrieben, wird hier eine weitere tsv-Datei, 'title.ratings.tsv.gz', eingelesen mit den
        selben Bedingungen.
    5.  Das gleiche wird mit der tsv-Datei 'title.crew.tsv.gz' getan.
    6.  Alle drei tsv-Dateien haben eine ID die sich 'tconst' nennt. Um die Dateien miteinander mergen zu können, werden
        sie auf den gemeinsame Spalte 'tconst' gesetzt. Mit how='inner' wird sicher gestellt, dass der Film in beiden
        Tabellen existiert. Diese wird in die Variable 'merged_data' gesetzt.
    7.  Nachdem mergen wird dann 'merged_data' in eine neue csv-Datei geschrieben.
"""

title_basics = pd.read_csv('title.basics.tsv.gz', sep='\t', low_memory=False)
title_basics = title_basics[title_basics['titleType'] == 'movie']
title_basics = title_basics.drop(columns=['endYear', 'titleType', 'originalTitle'])

title_ratings = pd.read_csv('title.ratings.tsv.gz', sep='\t', low_memory=False)

title_crew = pd.read_csv('title.crew.tsv.gz', sep='\t', low_memory=False)

merged_data = pd.merge(title_basics, title_ratings, on='tconst', how='inner')
merged_data = pd.merge(merged_data, title_crew, on='tconst', how='inner')

merged_data.to_csv('imdb1.csv', index=False, encoding='utf-8')
