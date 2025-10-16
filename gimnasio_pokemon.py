import os
os.environ["KERAS_BACKEND"] = "torch"
import tensorflow as tf
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from tensorflow import keras
from keras import layers
import numpy as np
import pandas as pd

import hazte_con_todos as fetch_data

DEBUG_LOG=[]

def model_battle_create(input_size):
    """ definicion y crecion del modelo """
    model = keras.Sequential([
        layers.Dense(128, activation='relu', input_shape=(input_size,)),
        layers.Dense(64, activation='relu'),
        layers.Dense(32,activation='relu'),
        layers.Dense(1, activation='sigmoid') # salida binaria, gana A o B
    ])

    model.compile(
        loss='binary_crossentropy',
        optimizer=keras.optimizers.Adam(1e-3),
        metrics=['accuracy']
    )
    return model


def type_effectiveness(attacking_type, defending_type):
    """ datos para calcular efectividad de cada tipo """
    effectiveness = {
        'normal':    {'rock':0.5, 'ghost':0, 'steel':0.5},
        'fire':      {'fire':0.5, 'water':0.5, 'grass':2, 'ice':2, 'bug':2, 'rock':0.5, 'dragon':0.5, 'steel':2},
        'water':     {'fire':2, 'water':0.5, 'grass':0.5, 'ground':2, 'rock':2, 'dragon':0.5},
        'electric':  {'water':2, 'electric':0.5, 'grass':0.5, 'ground':0, 'flying':2, 'dragon':0.5},
        'grass':     {'fire':0.5, 'water':2, 'grass':0.5, 'poison':0.5, 'ground':2, 'flying':0.5, 'bug':0.5, 'rock':2, 'dragon':0.5, 'steel':0.5},
        'ice':       {'fire':0.5, 'water':0.5, 'grass':2, 'ice':0.5, 'ground':2, 'flying':2, 'dragon':2, 'steel':0.5},
        'fighting':  {'normal':2, 'ice':2, 'rock':2, 'dark':2, 'steel':2, 'poison':0.5, 'flying':0.5, 'psychic':0.5, 'bug':0.5, 'ghost':0, 'fairy':0.5},
        'poison':    {'grass':2, 'fairy':2, 'poison':0.5, 'ground':0.5, 'rock':0.5, 'ghost':0.5, 'steel':0},
        'ground':    {'fire':2, 'electric':2, 'grass':0.5, 'poison':2, 'flying':0, 'bug':0.5, 'rock':2, 'steel':2},
        'flying':    {'electric':0.5, 'grass':2, 'fighting':2, 'bug':2, 'rock':0.5, 'steel':0.5},
        'psychic':   {'fighting':2, 'poison':2, 'psychic':0.5, 'dark':0, 'steel':0.5},
        'bug':       {'fire':0.5, 'grass':2, 'fighting':0.5, 'poison':0.5, 'flying':0.5, 'psychic':2, 'ghost':0.5, 'dark':2, 'steel':0.5, 'fairy':0.5},
        'rock':      {'fire':2, 'ice':2, 'fighting':0.5, 'ground':0.5, 'flying':2, 'bug':2, 'steel':0.5},
        'ghost':     {'normal':0, 'psychic':2, 'ghost':2, 'dark':0.5},
        'dragon':    {'dragon':2, 'steel':0.5, 'fairy':0},
        'dark':      {'fighting':0.5, 'psychic':2, 'ghost':2, 'dark':0.5, 'fairy':0.5},
        'steel':     {'fire':0.5, 'water':0.5, 'electric':0.5, 'ice':2, 'rock':2, 'fairy':2, 'steel':0.5},
        'fairy':     {'fire':0.5, 'fighting':2, 'poison':0.5, 'dragon':2, 'dark':2, 'steel':0.5},
    }
    return effectiveness.get(attacking_type, {}).get(defending_type, 1.0)

def stab(attacker_type, move_type):
    return 1.5 if attacker_type == move_type else 1.0


def calculate_damage(attacker, defender):
    """ fórmula de daño https://bulbapedia.bulbagarden.net/wiki/Damage """
    attack = attacker['attack']
    defense = defender['defense']
    level = 50 # valor de ejemplo
    power = 60 # valor de ejemplo
    effectiveness = type_effectiveness(attacker['type'], defender['type'])
    stab_value = stab(attacker['type'], attacker['type'])
    modifier = effectiveness * stab_value
    random_factor = np.random.uniform(0.85, 1.0)
    damage = (((2 * level / 5 + 2) * power * attack / defense) / 50 + 2) * modifier * random_factor
    
    debug_info = {
        "attacker": attacker['name'],
        "defender": defender['name'],
        "attack": attack,
        "defense": defense,
        "effectiveness": effectiveness,
        "stab": stab_value,
        "modifier": modifier,
        "random_factor": random_factor,
        "damage": damage
    }

    DEBUG_LOG.append(debug_info)
    if len(DEBUG_LOG) > 20:  # mantenerlo limpio
        DEBUG_LOG.pop(0)

    return damage



def datos_batalla(df):
    """ genera datos de entrenamiento para la red neuronal de batallas """
    types_dummies = pd.get_dummies(df['type'], prefix="type")
    type_cols = types_dummies.columns

    combates = []
    n = len(df)

    for i in range(n): # bucle anidado para recorrer todos los enfrentamientos posibles
        for j in range(i+1, n):  # j>i para evitar duplicados
            poke_a = df.iloc[i]
            poke_b = df.iloc[j]

            print(f"Pelea: {poke_a['name']} vs {poke_b['name']}") # log

            # calcular daño y ganador
            damage_a = calculate_damage(poke_a, poke_b)
            damage_b = calculate_damage(poke_b, poke_a)
            winner = 0 if damage_a > damage_b else 1    # 0 = poke_a gana, 1 = poke_b gana

            #codificar los tipos para que el modelo puda operar con ellos 
            def encode_types(poke):
                dummies = pd.get_dummies([poke['type']], prefix="type").reindex(columns=type_cols, fill_value=0)
                return list(dummies.iloc[0])

            # vector de entrada
            input_vector = (
                list(poke_a[['hp','attack','defense','special_attack','special_defense','speed']]) +
                encode_types(poke_a) +
                list(poke_b[['hp','attack','defense','special_attack','special_defense','speed']]) +
                encode_types(poke_b)
            )

            combates.append((input_vector, winner))

    # convierte la lista de combates a arrays para entrenamiento
    X = np.array([c[0] for c in combates])     #matriz de características (stats y tipo)
    y = np.array([c[1] for c in combates])     # etiqueta de ganador

    return X, y


def entrenar_modelo(model, X_train, y_train, X_val, y_val, epochs=20):
    history = model.fit(X_train, y_train, epochs=epochs, validation_data=(X_val, y_val))
    return history


def predict_winner(df, model, name_a, name_b, types_dummies_columns):
    poke_a = df[df['name'] == name_a].iloc[0]
    poke_b = df[df['name'] == name_b].iloc[0]

    calculate_damage(poke_a, poke_b)
    calculate_damage(poke_b, poke_a)

    input_vector = (
        list(poke_a[['hp','attack','defense','special_attack','special_defense','speed']]) +
        list(poke_a[types_dummies_columns]) +
        list(poke_b[['hp','attack','defense','special_attack','special_defense','speed']]) +
        list(poke_b[types_dummies_columns])
    )
    input_vector = np.array([input_vector])
    prob_b_gana = model.predict(input_vector, verbose=0)[0][0]

    if prob_b_gana > 0.5:
        winner = f"{name_b} gana"
        prob = prob_b_gana
    else:
        winner = f"{name_a} gana"
        prob = 1 - prob_b_gana
    
    return winner, prob
    



if __name__ == "__main__":
    print('+------ CAMPO DE ENTRENAMIENTO ----')

    while True:
        try:
            gen = int(input("Elige la generación a entrenar (1-9, 0 para todas): "))
            if gen not in fetch_data.gen_data:
                print("Generación no válida. Intenta de nuevo.")
                continue

            # Intentar cargar los datos
            if gen == 0:
                df = pd.read_csv("./data/all_gen_pokemon.csv")
            else:
                df = pd.read_csv(f"./data/{gen}_gen_pokemon.csv")
            break  # datos cargados correctamente, salimos del bucle

        except FileNotFoundError:
            print("Datos de Pokémon no disponibles.")
            opcion = input("¿Desea descargarlos? (y/n): ").lower()
            if opcion == 'y':
                chosen_gen = fetch_data.gen_data[gen]
                df = fetch_data.fetch_pokemon(chosen_gen['limit'], chosen_gen['offset'])
                os.makedirs('./data', exist_ok=True)
                if gen == 0:
                    df.to_csv("./data/all_gen_pokemon.csv", index=False)
                else:
                    df.to_csv(f"./data/{gen}_gen_pokemon.csv", index=False)
                print("Datos descargados y guardados correctamente.")
                break
            else:
                print("No se descargaron los datos. Elige otra generación.\n")

    X, y = datos_batalla(df)
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
    model = model_battle_create(input_size=X.shape[1])
    entrenar_modelo(model, X_train, y_train, X_val, y_val, epochs=10)

    os.makedirs('./models', exist_ok=True)

    
    if gen == 0:
        model.save('./models/pokemon_battle_model_all_gen.keras')

    else:
        model.save(f'./models/pokemon_battle_model_{gen}_gen.keras')

    model.save('./models/pokemon_battle_model_1_gen.keras')

    print("Modelo entrenado y guardado correctamente.")