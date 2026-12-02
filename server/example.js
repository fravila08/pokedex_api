import axios from 'axios';

const getPokemon = async () => {
    const response = await axios.get(
        "https://pokeapi.co/api/v2/pokemon/pikachu/"
    );
    console.log(response.status);
    console.log(response.data)
    let data = response.data
    console.log(
        data['sprites']['front_default']
    )
};