# 1. Importy
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Wczytanie danych (zmień nazwę pliku, jeśli masz inną!)
df = pd.read_csv(r'C:\Users\MSI\Desktop\9.2\HRDataset.csv')
# Mapowanie ocen wydajności na język polski
performance_translation = {
    'Exceeds': 'Przekracza oczekiwania',
    'Fully Meets': 'Spełnia oczekiwania',
    'Needs Improvement': 'Wymaga poprawy',
    'PIP': 'Plan poprawy',
    'N/A- too early to review': 'Brak oceny'
}

# Zamiana wartości w kolumnie
df['PerformanceScore'] = df['PerformanceScore'].replace(performance_translation)

# 3. Konwersja kolumn z datami
df['DateofHire'] = pd.to_datetime(df['DateofHire'], errors='coerce')
df['DateofTermination'] = pd.to_datetime(df['DateofTermination'], errors='coerce')
df['DOB'] = pd.to_datetime(df['DOB'], errors='coerce')

# 4. Ustalona data analizy
current_date = pd.to_datetime('2019-12-31')

# 5. Obliczanie stażu w dniach
df['Tenure'] = np.where(
    df['Termd'] == 0,
    (current_date - df['DateofHire']).dt.days,
    (df['DateofTermination'] - df['DateofHire']).dt.days
)

# 6. Obliczanie wieku
df['Age'] = (current_date - df['DOB']).dt.days // 365

# 7. Filtrowanie nieprawidłowych wartości wieku
df = df[(df['Age'] > 0) & (df['Age'] < 100)]

# 8. Rozkład ocen wydajności wg przełożonych
plt.figure(figsize=(14, 8))
sns.countplot(data=df, x='ManagerName', hue='PerformanceScore', palette='viridis')
plt.xticks(rotation=90)
plt.title('Rozkład ocen wydajności wg przełożonych')
plt.tight_layout()
plt.show()

# 9. Długość stażu wg źródła rekrutacji
plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x='RecruitmentSource', y='Tenure', palette='coolwarm')
plt.xticks(rotation=45)
plt.title('Długość stażu wg źródła rekrutacji')
plt.tight_layout()
plt.show()

# 10. Zadowolenie z pracy wg stanu cywilnego
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='MaritalDesc', y='EmpSatisfaction', palette='Pastel1')
plt.title('Zadowolenie z pracy wg stanu cywilnego')
plt.tight_layout()
plt.show()

# 11. Rozkład wieku pracowników (aktywni)
plt.figure(figsize=(10, 6))
sns.histplot(data=df[df['EmploymentStatus'] == 'Active'], x='Age', bins=20, kde=True)
plt.title('Rozkład wieku aktualnie zatrudnionych pracowników')
plt.tight_layout()
plt.show()

# 12. Liczba projektów specjalnych wg wieku
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Age', y='SpecialProjectsCount', alpha=0.7)
plt.title('Liczba specjalnych projektów wg wieku')
plt.tight_layout()
plt.show()

# 13. Korelacja między wiekiem a projektami
correlation = df[['Age', 'SpecialProjectsCount']].corr().iloc[0, 1]
print(f"Współczynnik korelacji: {correlation:.2f}")