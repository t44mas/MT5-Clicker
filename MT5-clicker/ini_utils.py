import configparser


def save_metatrader_ini(config, filename):
    ### Сохранение для mt-5
    with open(filename, 'w', encoding='utf-8') as f:
        for section in config.sections():
            f.write(f'[{section}]\n')
            for key, value in config.items(section):
                f.write(f'{key}={value}\n')  # без пробелов!
            f.write('\n')


def update_ini(from_date, to_date, input_file='files/example.ini', output_file='files/example.ini'):
    config = configparser.ConfigParser()
    config.optionxform = lambda option: option  # сохраняем регистр
    config.read(input_file, encoding='utf-8')
    from_data = config['Tester']['FromDate']
    to_data = config['Tester']['ToDate']
    # Изменение значений
    from_date = from_date.strftime("%Y-%m-%d")
    to_date = to_date.strftime("%Y-%m-%d")
    config['Tester']['FromDate'] = from_date
    config['Tester']['ToDate'] = to_date
    # Закрытие и сохранение файла
    save_metatrader_ini(config, output_file)
    print(from_data)
    print(to_data)
