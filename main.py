import pandas as pd
import os
os.environ["KERAS_BACKEND"] = "torch"
from tensorflow import keras
from PySide6.QtWidgets import QApplication, QWidget

import gimnasio_pokemon as mlearning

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

    # cargar datos
    #df_batalla = pd.read_csv('./data/all_pokemon.csv') 
    df_all = pd.read_csv('./data/all_pokemon.csv')
    df_for_damage = df_all.copy()

    df_batalla=df_all.iloc[0:150]
    types_dummies = pd.get_dummies(df_batalla['type'], prefix="type")
    type_cols = types_dummies.columns

    df_nn = pd.concat([df_batalla.drop('type', axis=1), types_dummies], axis=1)


    df = pd.concat([df_batalla, types_dummies], axis=1)

    # cargar modeo
    model = keras.models.load_model('./models/pokemon_battle_model_1_gen.keras')

    while True:
    # ingreso de pokemon
        poke_a = input('Pokemon A: ').lower()
        poke_b = input('Pokemon B: ').lower()

        # predecir
      #winner, prob, debug_a, debug_b = mlearning.predict_winner(df, model, poke_a, poke_b, type_cols)
        winner, prob = mlearning.predict_winner(df, model, poke_a, poke_b, type_cols)
        print(f"{winner} ({prob:.2%} de probabilidad)")
        print("DEBUG DAMAGE HISTORY:")
        debug_log = mlearning.DEBUG_LOG
        print_debug(debug_log[-2], "A -> B")
        print_debug(debug_log[-1], "B -> A")