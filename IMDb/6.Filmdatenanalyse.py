import pandas as pd
import numpy as np
import time
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import xgboost as xgb

"""
Diese Datei '6.Filmdatenanalyse.py' Spaltet das Dataset zu einem train-test-spilt und dann wird die Analyse durchgeführt

Ablauf:
    1.  Einlesen vom Dataset 'imdb4.csv' und in 'data' setzen
    2.  Für das train-test-spilt wird die Variabel in aus der eine Vorhersage getroffen wird entfernt, sowie die Variablen
        die nicht in dem Modell gebraucht werden. Die restlichen Variablen werden in 'X' gesetzt und die Variable die vorhergesagt
        wird, in 'y' gesetzt
    3.  Das Dataset wird gespaltet, während 80% für trainieren genutzt wird und 20% zum testen.
    4.  Erstellung des XGBoost Regressionsmodel
    5.  Das Modell wird mit den Trainingsdaten 'X_train' und 'y_train' trainiert und die Zeit gemessen wie lange das Modell braucht
    6.  Vorhersagen für das Test- und Trainset ausgeben
    7.  Mit numpy ein zufälligen Film Aussuchen, die eigentliche Rating und die Vorhersage Rating ausgeben
"""

data = pd.read_csv("imdb4.csv", encoding='utf-8', low_memory=False)

X = data.drop(columns=['averageRating', 'primaryTitle', 'genres'])
y = data['averageRating']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = xgb.XGBRegressor(
    n_estimators=500, learning_rate=0.05, max_depth=5, min_child_weight=1, gamma=0,
    subsample=0.8, objective='reg:squarederror', n_jobs=-1, random_state=42
)

print("Training XGBoost...")
start_time = time.time()
model.fit(X_train, y_train)
elapsed_time = time.time() - start_time

y_pred = model.predict(X_test)
TestMSE = mean_squared_error(y_test, y_pred)
Testr2 = r2_score(y_test, y_pred)

y_pred = model.predict(X_train)
TrainMSE = mean_squared_error(y_train, y_pred)
Trainr2 = r2_score(y_train, y_pred)

print(f" XGBoost abgeschlossen in {elapsed_time:.2f} Sekunden.")
print(f"    Test MSE: {TestMSE:.4f}")
print(f"    Test R²: {Testr2:.4f}\n")

print(f" XGBoost abgeschlossen in {elapsed_time:.2f} Sekunden.")
print(f"    Train MSE: {TrainMSE:.4f}")
print(f"    Train R²: {Trainr2:.4f}\n")

random_index = np.random.choice(X_test.index)
random_movie = data.loc[random_index, ['primaryTitle', 'averageRating']]
random_movie['PredictedRating'] = model.predict(X_test.loc[[random_index]])

print("\n Zufälliger Film mit Vorhersage:")
print("=" * 40)
print(f" Film: {random_movie['primaryTitle']}")
print(f" Tatsächliche Bewertung: {random_movie['averageRating']:.2f}")
predicted_rating = random_movie['PredictedRating'][0]
print(f" Vorhergesagte Bewertung: {predicted_rating:.2f}")
print("=" * 40)
