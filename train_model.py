import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

df = pd.read_excel("dataset/hasil_kualitas_air_lengkap.xlsx")

X = df[[
    "pH","DO (mg/L)","BOD (mg/L)","COD (mg/L)",
    "NO3-N (mg/L)","nitrit_mg/L",
    "Kadmium_mg/L","Hydrargyrum_mg/L","Plumbum_mg/L"
]]

y = df["Kategori"]

X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42
)

model=RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train,y_train)

joblib.dump(model,"model/model.pkl")

print("Model berhasil disimpan.")
