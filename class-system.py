class_options = {
    "Sniper":[10, 25, 10, .05, 2, 25],
    "Assassin":[10, 15, 25, .05, 2, 20],
    "Healer":[20, 25, 15, .05, 1.5, 10],
    "Controller":[15, 25, 10, .05, 1.5, 20],
    "Tank":[25, 15, 10, .05, 1.5, 20],
    "Soldier":[15, 10, 20, .05, 1.75, 25]
}

def select_class():
    player_choice = " "

    while player_choice not in class_options:
        print('Please select a class option:')
        for option in class_options:
            print(f'{list(class_options).index(option) + 1}.{option}')

        player_choice = int(input('Enter number:'))

        player_choice = list(class_options)[player_choice - 1]

    return player_choice

def base_class_stats(chosen_class):
    if chosen_class in class_options.keys():
        health = class_options[chosen_class][0]
        spirit = class_options[chosen_class][1]
        speed = class_options[chosen_class][2]
        crit_rate = class_options[chosen_class][3]
        crit_dmg = class_options[chosen_class][4]
        spirit_dmg = class_options[chosen_class][5]
    else:
        print('A class has not been selected!')

    return health, spirit, speed, crit_rate, crit_dmg, spirit_dmg




chosen_class = select_class()
health, spirit, speed, crit_rate, crit_dmg, spirit_dmg = base_class_stats(chosen_class)
print(f'\nYou selected {chosen_class}!')
print(f'Health: {health}\nSpirit: {spirit}\nSpeed: {speed}\nSpirit Dmg: {spirit_dmg}\nCrit Rate: {crit_rate * 100}%\nCrit Dmg: {crit_dmg * 100}%\n')
