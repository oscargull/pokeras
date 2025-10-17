import pandas as pd
import os
import random
from sklearn.model_selection import train_test_split
os.environ["KERAS_BACKEND"] = "torch"
from tensorflow import keras

import gimnasio_pokemon as mlearning
import hazte_con_todos as fetch_data

def print_debug(debug_info, direction="A -> B"):
    print(f"--- DEBUG DAMAGE {direction} ---")
    print(f"Attacker: {debug_info['attacker']}")
    print(f"Defender: {debug_info['defender']}")
    print(f"Attack: {debug_info['attack']}")
    print(f"Defense: {debug_info['defense']}")
    print(f"Effectiveness: {debug_info['effectiveness']}")
    print(f"STAB: {debug_info['stab']}")
    print(f"Modifier: {debug_info['modifier']}")
    print(f"Random factor: {debug_info['random_factor']}")
    print(f"Damage: {debug_info['damage']}")
    print("---------------------------\n")


if __name__== '__main__':
    #selector de generacion
    while True:
        try:
            gen = int(input("Elige la generación (1-9, 0 para todas): "))
            if gen not in fetch_data.gen_data:
                print("Generación no válida. Intenta otra vez.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Debe ser un número entre 0 y 9.")

    # definir rutas
    data_path = f"./data/{gen}_gen_pokemon.csv" if gen != 0 else "./data/all_pokemon.csv"
    model_path = f"./models/pokemon_battle_model_{gen}_gen.keras" if gen != 0 else "./models/pokemon_battle_model_all_gen.keras"
    os.makedirs('./data', exist_ok=True)
    os.makedirs('./models', exist_ok=True)

    #cargar datos
    if not os.path.exists(data_path):
        print("Datos de Pokémon no encontrados.")
        opt = input("¿Deseas descargarlos? (y/n): ").lower()
        if opt == "y":
            chosen_gen = fetch_data.gen_data[gen]
            df = fetch_data.fetch_pokemon(chosen_gen["limit"], chosen_gen["offset"])
            df.to_csv(data_path, index=False)
            print(f"Datos descargados y guardados en {data_path}")
        else:
            print("No se descargaron los datos. Saliendo...")
            exit()
    else:
        df = pd.read_csv(data_path)


    #cargar modelo
    if os.path.exists(model_path):
        model = keras.models.load_model(model_path)
        print(f"Modelo de generación {gen} cargado correctamente.")
    else:
        print(f"No existe modelo para generación {gen}. Entrenando nuevo modelo...")
        X, y = mlearning.datos_batalla(df)
        X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
        model = mlearning.model_battle_create(input_size=X.shape[1])
        model.fit(X_train, y_train, epochs=10, validation_data=(X_val, y_val))
        model.save(model_path)
        print(f"Modelo entrenado y guardado en {model_path}")

    """ batalla """
    types_dummies = pd.get_dummies(df['type'], prefix="type")
    type_cols = types_dummies.columns
    df_batalla = pd.concat([df, types_dummies], axis=1)

    while True:
        poke_a = input('Pokemon A ("r" para aleatorio): ').lower()
        poke_b = input('Pokemon B ("r" para aleatorio): ').lower()

        # pokemon random
        if poke_a == "r":
            poke_a = random.choice(df['name']).lower()
        if poke_b == "r":
            poke_b = random.choice(df['name']).lower()

        # validar que existen
        if poke_a not in df['name'].str.lower().values or poke_b not in df['name'].str.lower().values:
            print("Uno de los Pokémon no existe. Intenta de nuevo.")
            continue

        # predecir
        winner, prob = mlearning.predict_winner(df_batalla, model, poke_a, poke_b, type_cols)
        print(f"{winner} ({prob:.2%} de probabilidad)")
        print("DEBUG DAMAGE HISTORY:")
        debug_log = mlearning.DEBUG_LOG
        print_debug(debug_log[-2], "A -> B")
        print_debug(debug_log[-1], "B -> A")