"""Conseguir los datos de pokemons"""
import pandas as pd
import requests
import os

gen_data = {
    1: {'limit': 151, 'offset': 0},
    2: {'limit': 251, 'offset': 152},
    3: {'limit': 386, 'offset': 252},
    4: {'limit': 493, 'offset': 387},
    5: {'limit': 649, 'offset': 494},
    6: {'limit': 721, 'offset': 650},
    7: {'limit': 809, 'offset': 722},
    8: {'limit': 898, 'offset': 810},
    9: {'limit': 1010, 'offset': 899},
    0: {'limit': 100000, 'offset': 0},  # todas las generaciones
}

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


if __name__ == '__main__':
    print('+--------POKEDEX---------|')

    while True:
        try:
            gen = int(input(f'|-> Elige la generación a conseguir (0 para todas, 1-9): '))

            if gen < 0 or gen > 9:
                raise ValueError(f"Número fuera de rango (0-9)")

            break  # input válido
        except ValueError as e:
            print(f"Entrada inválida: {e}. Inténtalo de nuevo.")

    chosen_gen = gen_data[gen]
    df = fetch_pokemon(chosen_gen['limit'], chosen_gen['offset'])

    os.makedirs('./data', exist_ok=True)

    if gen == 0:
        df.to_csv("./data/all_gen_pokemon.csv", index=False)
    else:
        df.to_csv(f"./data/{gen}_gen_pokemon.csv", index=False)

    print("Pokemon descargados y guardados correctamente.")