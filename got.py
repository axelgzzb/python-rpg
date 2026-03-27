"""
Pràctica 3 - Joc de Trons
Axel González

"""

import random

herois = []
id_heroi_actual = 0
partides = []
id_partida_actual = 0
enemics = [
    {'tipus': 'Caminant_Blanc', 'atac': 200, 'defensa': 100, 'vida': 500},
    {'tipus': 'Trol', 'atac': 100, 'defensa': 50, 'vida': 400},
    {'tipus': 'Orc', 'atac': 50, 'defensa': 25, 'vida': 300},
    {'tipus': 'Nan', 'atac': 25, 'defensa': 15, 'vida': 250}]

def crear_heroi():
    global id_heroi_actual
    print("◉ Creació de l'Heroi ◉")
    nom_heroi = input("Nom de l'heroi: ")
    while any(heroi['Nom'] == nom_heroi for heroi in herois):
        print("Aquest nom ja existeix. Si us plau, tria'n un de nou.")
        nom_heroi = input("Nom de l'heroi: ")

    password = input("Crea un password (mínim 5 caràcters): ")
    while len(password) < 5:
        print("El password ha de tenir com a mínim 5 caràcters.")
        password = input("Crea un password (mínim 5 caràcters): ")

    tipus_heroi = seleccionar_tipus_heroi()

    nou_heroi = {
        'ID': id_heroi_actual,
        'Nom': nom_heroi,
        'Password': password,
        'Atac': tipus_heroi['Atac'],
        'Defensa': tipus_heroi['Defensa'],
        'Punts de vida màxim': 500,
        'Punts de vida actuals': 500,
        'Puntuació': 0,
        'Número de Partides': 0,
        'Nivell': 0
    }

    herois.append(nou_heroi)
    id_heroi_actual += 1

    print("Heroi creat amb èxit.\n"
    "Et donem la benvinguda, heroi", nom_heroi, "!\n"
    "Tornant al menú inicial...")

def seleccionar_tipus_heroi():
    print("Tipus d'Herois disponibles:")
    print("1. Melcior (Atac:200 Defensa:100)\n"
          "2. Gaspar (Atac:100 Defensa:50)\n"
          "3. Baltasar (Atac:50 Defensa:25)\n"
          "4. Santa (Atac:25 Defensa:15)")

    tipus_heroi = input("Selecciona l'heroi que vulguis: ")
    while tipus_heroi not in ['1', '2', '3', '4']:
        print("Selecciona un número del 1 al 4.")
        tipus_heroi = input("Selecciona l'heroi que vulguis: ")

    if tipus_heroi == '1':
        return {'Atac': 200, 'Defensa': 100}
    elif tipus_heroi == '2':
        return {'Atac': 100, 'Defensa': 50}
    elif tipus_heroi == '3':
        return {'Atac': 50, 'Defensa': 25}
    elif tipus_heroi == '4':
        return {'Atac': 25, 'Defensa': 15}

def mostrar_herois():
    print("◉ Llista d'Herois ◉")
    for heroi in herois:
        tipus = obtenir_tipus_heroi(heroi)
        print(f"ID: {heroi['ID']}, Nom: {heroi['Nom']}, Tipus: {tipus}, Nivell: {heroi['Nivell']}, "
              f"Punts d'Atac: {heroi['Atac']}, Punts de Defensa: {heroi['Defensa']}, "
              f"Punts de Vida: {heroi['Punts de vida actuals']}, Partides Jugades: {heroi['Número de Partides']}")

def obtenir_tipus_heroi(heroi):
    tipus_herois = {
        'Melcior': {'Atac': 200, 'Defensa': 100},
        'Gaspar': {'Atac': 100, 'Defensa': 50},
        'Baltasar': {'Atac': 50, 'Defensa': 25},
        'Santa': {'Atac': 25, 'Defensa': 15}}
    for nom_tipus, stats in tipus_herois.items():
        if stats == {'Atac': heroi['Atac'], 'Defensa': heroi['Defensa']}:
            return nom_tipus

def log_in(): #LOG IN DE L'HEROI JA CREAT
    if not herois:
        print("Per fer log in has de crear almenys un heroi.")
        return

    login_correctes = False
    heroi_actual = None

    while not login_correctes:
        escriure_nom_heroi = input("Quin heroi vols utilitzar?: ")
        escriure_password = input("Escriu la contrassenya: ")

        for heroi in herois:
            if heroi['Nom'] == escriure_nom_heroi and heroi['Password'] == escriure_password:
                heroi_actual = heroi
                menu_log_in(heroi_actual)
                login_correctes = True

        if not login_correctes:
            print("Heroi o password incorrectes. Intenta-ho de nou.")

def menu_log_in(heroi_actual): #MENÚ DE LOG IN
    while True:
        print("♆  Menú Log In ♆")
        print("1. Consultar Dades")
        print("2. Jugar Partida")
        print("3. Consultar Partides")
        print("4. Log Out")
        opcio_menu_log_in = input("Seleccioneu què voleu fer: ")

        if opcio_menu_log_in == "1":
            consultar_dades(heroi_actual)
        elif opcio_menu_log_in == "2":
            jugar_partida(heroi_actual)
        elif opcio_menu_log_in == "3":
            consultar_partides()
        elif opcio_menu_log_in == "4":
            print("Tornant al menú inicial...")
            break
        else:
            print("Introdueix una opció vàlida.")

def consultar_dades(heroi_actual): #CONSULTAR DADES
    print("♆ Consulta de Dades ♆")
    tipus = obtenir_tipus_heroi(heroi_actual)
    print(f"ID: {heroi_actual['ID']}, Nom: {heroi_actual['Nom']}, Tipus: {tipus}, "
          f"Nivell: {heroi_actual['Nivell']}, Puntuació: {heroi_actual['Puntuació']}, "
          f"Número de Partides: {heroi_actual['Número de Partides']}, Punts de Vida: {heroi_actual['Punts de vida actuals']}")


def crear_enemic(tipus):
    tipus_enemics = {
        'Caminant_Blanc': {'atac': 200, 'defensa': 100, 'vida': 500},
        'Trol': {'atac': 100, 'defensa': 50, 'vida': 400},
        'Orc': {'atac': 50, 'defensa': 25, 'vida': 300},
        'Nan': {'atac': 25, 'defensa': 15, 'vida': 250}
    }


    return {'tipus': tipus, 'atac': tipus_enemics[tipus]['atac'], 'defensa': tipus_enemics[tipus]['defensa'], 'vida': tipus_enemics[tipus]['vida']}


def jugar_partida(heroi_actual): #JUGAR PARTIDA
    global id_partida_actual
    print("※ Nova Partida ※")
    
    tipus_enemics_disponibles = ['Caminant_Blanc', 'Trol', 'Orc', 'Nan']
    
    tipus_enemics_partida = [random.choice(tipus_enemics_disponibles) for i in range(5)]
    
    enemics_partida = [crear_enemic(tipus) for tipus in tipus_enemics_partida]
    
    print("Enemics:")
    for idx, participant in enumerate(enemics_partida, start=1):
        if 'tipus' in participant:
            print(f"{idx}. Tipus: {participant['tipus']}, Atac: {participant['atac']}, Defensa: {participant['defensa']}, "
                  f"Punts de Vida: {participant['vida']}")
        else:
            print(f"{idx}. Nom: {participant['Nom']}, Atac: {participant['Atac']}, Defensa: {participant['Defensa']}, "
                  f"Punts de Vida: {participant['Punts de vida actuals']}")
            
    heroi_actual['Punts de vida actuals'] = heroi_actual['Punts de vida màxim']
    torns = 0

    while True: #INICI DELS TORNS
        torns += 1
        print(f"\n⚔ Torn {torns} ⚔")
        print(f"{heroi_actual['Nom']} - Punts de Vida: {heroi_actual['Punts de vida actuals']}")

        for idx, participant in enumerate(enemics_partida, start=1):
            if 'tipus' in participant and participant['vida'] > 0:
                print(f"{idx}. {participant['tipus']} - Punts de Vida: {participant['vida']}")
            elif 'Nom' in participant and participant['Punts de vida actuals'] > 0:
                print(f"{idx}. {participant['Nom']} - Punts de Vida: {participant['Punts de vida actuals']}")

        try:
            enemic_seleccionat = int(input("A quin enemic vols atacar? (1-5): "))  # Tria de l'enemic

            if 1 <= enemic_seleccionat <= 5:
                enemic_seleccionat -= 1

                if 'vida' in enemics_partida[enemic_seleccionat] and enemics_partida[enemic_seleccionat]['vida'] > 0:
                    fer_atac(heroi_actual, enemics_partida[enemic_seleccionat])
                    fer_atac(enemics_partida[(torns - 1) % len(enemics_partida)], heroi_actual)

                elif 'Punts de vida actuals' in enemics_partida[enemic_seleccionat] and enemics_partida[enemic_seleccionat]['Punts de vida actuals'] > 0:
                    fer_atac(heroi_actual, enemics_partida[enemic_seleccionat])
                    fer_atac(enemics_partida[(torns - 1) % len(enemics_partida)], heroi_actual)

                else:
                    print("Tria un enemic amb vida.")

            else:
                print("Tria un enemic vàlid.")

        except ValueError:
            print("Si us plau, introdueix un número vàlid.")


        if heroi_actual['Punts de vida actuals'] <= 0: #GAME OVER
            print("☠ GAME OVER ☠" "\nT'has quedat sense vida.""\n Tornant al menú de Log In...")
            heroi_actual['Número de Partides'] += 1
            guardar_dades_partida(heroi_actual, enemics_partida, resultat_partida=0)  #L'HEROI PERD
            break
        if all(participant['vida'] <= 0 for participant in enemics_partida):
            print("\n✭ Enhorabona, has guanyat la partida! ✭")
            heroi_actual['Puntuació'] += 1
            heroi_actual['Número de Partides'] += 1
            heroi_actual['Nivell'] += 1
            guardar_dades_partida(heroi_actual, enemics_partida, resultat_partida=1) #L'HEROI GUANYA
            print("Tornant al menú de Log In...")
            break

def fer_atac(atacant, defensor): #ATAC
    if 'Atac' in atacant:
        atac = random.randint(1, atacant['Atac'])
    else:
        atac = random.randint(1, atacant['atac'])

    if 'Defensa' in defensor:
        defensa = defensor['Defensa']
    else:
        defensa = defensor['defensa']

    if 'vida' in defensor:
        defensor['vida'] -= max(0, atac - defensa)
    else:
        defensor['Punts de vida actuals'] -= max(0, atac - defensa)

    if 'Nom' in atacant:
        atacant_nom = atacant['Nom']
    else:
        atacant_nom = atacant['tipus'] if 'tipus' in atacant else "Unknown"

    defensor_nom = defensor['Nom'] if 'Nom' in defensor else defensor['tipus']

    print(f"{atacant_nom} ataca a {defensor_nom} amb {atac} punts.")

    if atac - defensa > 0:
        print(f"Has tret {atac} punts de vida a {defensor_nom}.")
    else:
        print(f"{defensor_nom} ha bloquejat l'atac i no s'ha causat cap dany.")

def guardar_dades_partida(heroi_actual, enemics_partida, resultat_partida):
    global id_partida_actual
    nova_partida = {
        'ID': id_partida_actual,
        'Heroi': heroi_actual['ID'],
        'Resultat': resultat_partida}
    partides.append(nova_partida)
    id_partida_actual += 1


def consultar_partides():
    print("♆ Llista de Partides ♆")
    for partida in partides:
        heroi_partida = next((heroi for heroi in herois if heroi['ID'] == partida['Heroi']), None)
        if heroi_partida:
            resultat = "Guanyada" if partida['Resultat'] == 1 else "Perduda"
            print(f"ID partida: {partida['ID']}, Heroi: {heroi_partida['Nom']}, Resultat: {resultat}")
        else:
            print(f"ID partida: {partida['ID']}, Heroi: {partida['Heroi']}, Resultat: Desconegut (heroi no trobat)")

def ranking():
    print("♆ Ranking ♆")
    herois_ordenats = sorted(herois, key=lambda x: x['Puntuació'], reverse=True)
    for idx, heroi in enumerate(herois_ordenats, start=1):
        print(f"{idx}. Nom: {heroi['Nom']}, Puntuació: {heroi['Puntuació']}, "
              f"Número de Partides: {heroi['Número de Partides']}, Nivell: {heroi['Nivell']}")

def log_out():
    print("Sortint...")

# MENÚ PRINCIPAL
while True:
    print("☬ Menú Inicial ☬")
    print("1. Crear Heroi")
    print("2. Mostrar Herois")
    print("3. Fer Log-In")
    print("4. Ranking")
    print("5. Sortir")

    opcio_menu_inicial = input("Seleccioneu què voleu fer: ")

    if opcio_menu_inicial == "1":
        crear_heroi()
    elif opcio_menu_inicial == "2":
        mostrar_herois()
    elif opcio_menu_inicial == "3":
        log_in()
    elif opcio_menu_inicial == "4":
        ranking()
    elif opcio_menu_inicial == "5":
        print("Joc finalitzat.")
        break
    else:
        print("Si us plau, introdueix una opció vàlida.")
