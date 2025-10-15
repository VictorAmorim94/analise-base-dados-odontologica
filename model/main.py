import pandas as pd
import numpy as np

# Parameters
np.random.seed(42)
num_patients = 2500
num_days = 730  # 2 years
start_date = pd.Timestamp("2023-01-01")

# Pricing rules
procedure_prices = {
    "Clareamento": [600, 1200],
    "Limpeza": [200],
    "Canal": [650, 1000],
    "Extração": [200, 350, 500],
    "Restauração": [250]
}

procedures = ["Limpeza", "Clareamento", "Canal", "Extração", "Restauração"]
payment_types = ["Cartão", "Dinheiro", "Pix"]
dentists = ["Dr. Silva", "Dra. Rocha", "Dr. Pereira"]

# Generate patients
patient_ids = np.arange(1, num_patients + 1)
names = [f"Paciente_{i}" for i in patient_ids]
genders = np.random.choice(["M", "F"], size=num_patients)
ages = np.random.randint(18, 70, size=num_patients)

# Generate appointments
appointments = []
current_date = start_date

for day in range(num_days):
    num_appointments = np.random.randint(5, 11)  # 5 to 10 per day
    for _ in range(num_appointments):
        patient = np.random.choice(patient_ids)
        # First consultation always cleaning
        procedure = "Limpeza" if np.random.rand() < 0.2 else np.random.choice(procedures)
        price = np.random.choice(procedure_prices[procedure])
        payment = np.random.choice(payment_types)
        parcels = np.random.randint(1, 12) if payment == "Cartão" else 1

        appointments.append([
            patient,
            names[patient - 1],
            ages[patient - 1],
            genders[patient - 1],
            procedure,
            current_date,
            price,
            payment,
            parcels,
            np.random.choice(dentists),
            np.random.choice(["Sim", "Não"])
        ])
    current_date += pd.Timedelta(days=1)

df = pd.DataFrame(appointments, columns=["Paciente_ID", "Nome", "Idade", "Gênero", "Procedimento", "Data_Procedimento", "Valor", "Pagamento", "Parcelas", "Dentista", "Retorno"])

file_path = "D:\\portifólio\\analise-base-dados-odontologica\\data\\base_clinica_odontologica_regras.csv"
df.to_csv(file_path, index=False)

file_path
