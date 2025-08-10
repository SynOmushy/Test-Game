discipline_options = {
        "Soul Mender": { 
            "desc": "Harness the energy of the soul and perform abilities that recover your allies and infuse them with support.",
            "hp": 25, "spr": 60, "spd": 8, "spr_mod": 15, "c_rate": .05, "c_dmg": 1.5
        },
        "Aegis Warden": { 
            "desc": "Be the shield. Force enemies to engage you and provide your team with advantageous openings.",
            "hp": 35, "spr": 40, "spd": 7, "spr_mod": 20, "c_rate": .05, "c_dmg": 1.5
        },
        "Veil Reaper": { 
            "desc": "Eliminate priority targets with precise and fatal strikes, just remember to watch your step.",
            "hp": 15, "spr": 50, "spd": 10, "spr_mod": 30, "c_rate": .1, "c_dmg": 2
        },
        "Chaos Weaver": {
            "desc": "Fear no army, for they are mere ants to your arsenal of powerful area denial and crowd bursting arts.",
            "hp": 20, "spr": 50, "spd": 8, "spr_mod": 25, "c_rate": .05, "c_dmg": 1.75
        }
}

class Discipline:
    def __init__(self, name='', desc='', hp=0, spr=0, spd=0, spr_mod=0, c_rate=0, c_dmg=0):
        self.name = name
        self.desc = desc
        self.hp = hp
        self.spr = spr
        self.spd = spd
        self.spr_mod = spr_mod
        self.c_rate = c_rate
        self.c_dmg = c_dmg
        
    def show_details(self):
        print(f'''-----{self.name}-----
Description: {self.desc}
Health: {self.hp}
Spirit: {self.spr}
Speed: {self.spd}
Spirit Damage: {self.spr_mod}
Crit Rate: {self.c_rate * 100}%
Crit Damage: {self.c_dmg * 100}%''')

def select_discipline():
    while True:
        print('\nSelect one of the following disciplines.\n')
        for i, discipline in enumerate(discipline_options):
            print(f'{i + 1}.{discipline}')

        try:
            selection = int(input('Please enter a number: ')) - 1
            if selection in range(0, len(discipline_options)):
                name = list(discipline_options.keys())[selection]
                stats = discipline_options[name]

                print(f'\n{name}:\n{stats["desc"]}')
            
                confirm = input('Confirm Selection[Y/n]: ').strip().lower()
                if confirm in ('y', ''):
                    return Discipline(name=name, **stats)
            else:
                print(f'Please enter a number between 1 and {len(discipline_options)}')
        except ValueError:
            print('Please enter a valid number.')

#player_discipline = select_discipline()
#player_discipline.show_details()
