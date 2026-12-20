import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ds_inquilinos_v3.csv")

# Limpiar y convertir presupuesto_renta a numérico
df["presupuesto_renta"] = pd.to_numeric(
    df["presupuesto_renta"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)

# Renta mediana por nivel educativo
res = df.groupby("nivel_educativo")["presupuesto_renta"].median().sort_values()
print(res)

res.plot(kind="barh", color="#4A90E2", title="Renta mediana por nivel educativo")
plt.xlabel("Presupuesto de renta mediano")
plt.tight_layout()
plt.savefig("figuras/p21.png")
print("Gráfica guardada en figuras/p21.png")
