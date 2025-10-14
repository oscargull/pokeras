"""Conseguir los datos de pokemons"""
import pandas as pd
import requests
import random

#Descarga lista de pokemon desde PokeAPI y devuelve un dataframe
def fetch_pokemon(limit, offset):
    url = f'https://pokeapi.co/api/v2/pokemon?limit={limit}&offset={offset}'
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    df_results = pd.DataFrame(data['results'])

    list_of_dfs = []
    for i, row in df_results.iterrows():
        df_poke = get_pokemon(row['url'])
    
        #omitir los pokemons especiales 
        if not df_poke.empty and not df_poke['is_default'].iloc[0]:
            print(f"Reached non-default Pokemon at index {i}, stopping.")
            break
    
        if not df_poke.empty:
            list_of_dfs.append(df_poke)
    
        print('pkmn num:', i)
    
    # concatenar todos los pokemon
    df_all = pd.concat(list_of_dfs, ignore_index=True)
    return df_all


def get_pokemon(url):
    #el formato de url es 'https://pokeapi.co/api/v2/pokemon/{index}/'
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        #campos a fetchear
        species_data = requests.get(data['species']['url']).json()
        generation = species_data['generation']['name']
        dict = {
            'name': data['name'],
            'hp': data['stats'][0]['base_stat'],
            'attack': data['stats'][1]['base_stat'],
            'defense': data['stats'][2]['base_stat'],
            'special_attack': data['stats'][3]['base_stat'],
            'special_defense': data['stats'][4]['base_stat'],
            'speed': data['stats'][5]['base_stat'],
            'type': data['types'][0]['type']['name'],
            #'abilities': abilities,
            'generation': generation,
            'weight': data['weight'],
            'height': data['height'],
            'base_experience': data['base_experience'],
            'is_default': data['is_default']
        }
        df = pd.DataFrame([dict])
        return df
    except requests.exceptions.HTTPError:
        print(f"{url} no encontrada, omitiendo...")
        return pd.DataFrame() # dataframe vacio en caso de error