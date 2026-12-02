const getPokemon = async () => {
  const response = await axios.get("http://localhost:8000/api/get-image/charizard/");
  console.log(response.data);
};
getPokemon()