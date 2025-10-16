import pandas as pd
import os
import fetch_pokemon as fetch_pkmn

if __name__== '__main__':

    # Cargar datos
    #df_batalla = pd.read_csv('./data/all_pokemon.csv') 
    df_all = pd.read_csv('./data/all_pokemon.csv')
    df= df_all.copy()
