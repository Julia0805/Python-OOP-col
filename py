import seaborn as sns
import matplotlib.pyplot as plt

# Настройка размера графика
plt.figure(figsize=(10, 6))

# Построение Boxplot
# x - категориальная переменная (Класс)
# y - числовая переменная (Признак V1)
sns.boxplot(x='Class', y='V1', data=df, palette='Set2')

# Добавление названий
plt.title('Boxplot признака V1: Сравнение Нормальных и Мошеннических транзакций', fontsize=14)
plt.xlabel('Класс (0: Норма, 1: Фрод)', fontsize=12)
plt.ylabel('Значение V1', fontsize=12)

# Ограничим ось Y, чтобы лучше видеть "ящики", так как выбросы могут быть очень глубокими
plt.ylim([-25, 5])

plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
