from classes import MT5Clicker

start_date = '2023-01-01'
end_date = '2023-12-31'
time_interval = 15  # колво дней для анализа
# shift = 30 #сдвиг в днях
if __name__ == '__main__':
    Clicker = MT5Clicker(start_date, end_date, time_interval)
    Clicker.main()
