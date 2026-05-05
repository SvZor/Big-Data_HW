import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Читаем данные
df = pd.read_csv('weather_data.csv')

# Настройка стиля
sns.set_style("darkgrid")
plt.rcParams['font.size'] = 12

# График 1: Температура по городам
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
colors = ['red', 'blue', 'green', 'orange', 'purple', 'brown']
bars = plt.bar(df['city'], df['temperature'], color=colors)
plt.title('Температура в разных городах мира', fontsize=14)
plt.xlabel('Город')
plt.ylabel('Температура (°C)')
plt.xticks(rotation=45)

# Добавляем значения на столбцы
for bar, temp in zip(bars, df['temperature']):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
             f'{temp:.1f}°C', ha='center', va='bottom', fontsize=10)

# График 2: Гистограмма распределения температур
plt.subplot(1, 2, 2)
plt.hist(df['temperature'], bins=5, color='skyblue', edgecolor='black', alpha=0.7)
plt.title('Распределение температуры', fontsize=14)
plt.xlabel('Температура (°C)')
plt.ylabel('Количество городов')

plt.tight_layout()
plt.savefig('weather_plots.png', dpi=150, bbox_inches='tight')
plt.show()

print("\n✅ Графики сохранены в 'weather_plots.png'")