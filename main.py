import pandas as pd
import os
import fetch_pokemon as fetch_pkmn

if __name__== '__main__':

    #pokemon ascii

    #eliga generacion (0 para todos los pokemon)
        #desea fetchear o usar datos preparados?
    df=fetch_pkmn.fetch_pokemon(10000,0)
    print(df)


    os.makedirs('./data', exist_ok=True)
    df.to_csv('data/all_pokemon.csv')
