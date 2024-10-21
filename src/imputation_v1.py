import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.impute import KNNImputer
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

csv_path = "../data/df_clean.csv"
df = pd.read_csv(csv_path, sep=';')

list_y = ["Yield strength / MPa", 
    "Ultimate tensile strength / MPa", 
    "Elongation / %", 
    "Reduction of Area / %", 
    "Charpy temperature / deg C", 
    "Charpy impact toughness / J"]

X = df.drop(list_y, axis=1)
y = df[list_y]

liste_median_impute = [
    'Oxygen concentration / parts per million by weight', 
    'Vanadium concentration / (weight%)',
    'Combined Sulphur and Phosphorus concentration / %'
]

liste_knn_impute = [
    'Nickel concentration / (weight%)',
    'Chromium concentration / (weight%)',
    'Molybdenum concentration / (weight%)',
    'Copper concentration / (weight%)', 
    'Titanium concentration / parts per million by weight', 
    'Nitrogen concentration / parts per million by weight', 
    'Aluminium concentration / parts per million by weight',
    'Niobium concentration / parts per million by weight'
]

#TODO : faire des pipelines pour chaque type d'imputation 
