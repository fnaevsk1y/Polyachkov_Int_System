#zadanie_1
import pandas as pd

# Загрузка данных (предполагая, что данные уже загружены в df)
df = pd.read_csv('ncr_ride_bookings.csv')

# 1. Выборка нужных столбцов и вывод первых 5 строк
selected_columns = ['Booking ID', 'Date', 'Time', 'Booking Status', 'Vehicle Type', 'Payment Method']
subset = df[selected_columns]
print("1. Первые 5 строк выбранных столбцов:")
print(subset.head(5))
print("\n" + "="*80 + "\n")
# 2. Фильтрация отмененных водителем бронирований
cancelled_by_driver = df[df['Booking Status'] == 'Cancelled by Driver']
print("2. Бронирования, отмененные водителем:")
print(cancelled_by_driver[selected_columns].head(10))  # покажем первые 10
print(f"Всего найдено: {len(cancelled_by_driver)} бронирований")
print("\n" + "="*80 + "\n")

# 3. Фильтрация бронирований Auto с Booking Value > 500
auto_high_value = df[(df['Vehicle Type'] == 'Auto') & (df['Booking Value'] > 500)]
print("3. Бронирования Auto с Booking Value > 500:")
print(auto_high_value[selected_columns + ['Booking Value']].head(10))
print(f"Всего найдено: {len(auto_high_value)} бронирований")
print("\n" + "="*80 + "\n")

# 4. Фильтрация бронирований за март 2024 года
# Создаем столбец с полной датой-временем
df['booking_datetime'] = pd.to_datetime(df['Date'] + ' ' + df['Time'])

# Фильтрация по марту 2024 года
march_2024_bookings = df[
    (df['booking_datetime'] >= '2024-03-01') &
    (df['booking_datetime'] <= '2024-03-31 23:59:59')
]
print("4. Бронирования за март 2024 года:")
print(march_2024_bookings[selected_columns].head(10))
print(f"Всего найдено: {len(march_2024_bookings)} бронирований")
print(f"Период: с {march_2024_bookings['booking_datetime'].min()} по {march_2024_bookings['booking_datetime'].max()}")

# Дополнительно: покажем статистику по месяцам для проверки
print("\nРаспределение бронирований по месяцам:")
df['month'] = df['booking_datetime'].dt.to_period('M')
monthly_counts = df['month'].value_counts().sort_index()
print(monthly_counts.head(12))  # покажем первые 12 месяцев

#zadanie_2
import pandas as pd

df = pd.read_csv('ncr_ride_bookings.csv')

# Создаем столбец booking_datetime из Date и Time
df['booking_datetime'] = pd.to_datetime(df['Date'] + ' ' + df['Time'])

# 1. Выборка нужных столбцов и вывод первых 5 строк
selected_columns = ['Booking ID', 'booking_datetime', 'Booking Status', 'Vehicle Type', 'Payment Method']
subset = df[selected_columns]

print("=" * 80)
print("1. ПЕРВЫЕ 5 СТРОК ВЫБРАННЫХ СТОЛБЦОВ:")
print("=" * 80)
print(subset.head(5))
print("\n")

# 2. Фильтрация отмененных водителем бронирований
cancelled_by_driver = df[df['Booking Status'] == 'Cancelled by Driver']

print("=" * 80)
print("2. ВСЕ БРОНИРОВАНИЯ, ОТМЕНЕННЫЕ ВОДИТЕЛЕМ:")
print("=" * 80)
print(cancelled_by_driver[selected_columns])
print(f"\nВсего найдено: {len(cancelled_by_driver)} бронирований")
print("\n")

# 3. Фильтрация бронирований Auto с Booking Value > 500
auto_high_value = df[(df['Vehicle Type'] == 'Auto') & (df['Booking Value'] > 500)]

print("=" * 80)
print("3. БРОНИРОВАНИЯ AUTO С BOOKING VALUE > 500:")
print("=" * 80)
print(auto_high_value[selected_columns + ['Booking Value']])
print(f"\nВсего найдено: {len(auto_high_value)} бронирований")
print("\n")

# 4. Фильтрация бронирований за март 2024 года
march_2024_bookings = df[
    (df['booking_datetime'] >= '2024-03-01') &
    (df['booking_datetime'] <= '2024-03-31 23:59:59')
]

print("=" * 80)
print("4. БРОНИРОВАНИЯ ЗА МАРТ 2024 ГОДА:")
print("=" * 80)
print(march_2024_bookings[selected_columns])
print(f"\nВсего найдено: {len(march_2024_bookings)} бронирований")
print(f"Период: с {march_2024_bookings['booking_datetime'].min()} по {march_2024_bookings['booking_datetime'].max()}")