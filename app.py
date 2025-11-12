from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import requests

API ="https://pokeapi.co/api/v2/pokemon/"
app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'  



@app.route('/')
def index():
    return render_template('index.html')


@app.route('/search', methods=['POST'])
def search_pokemon():
    pokemon_name = request.form.get('pokemon_name', '').strip().lower()
    
    if not pokemon_name:
        flash('por favor, ingresa un nombre de pokemon', 'error') 
        return redirect(url_for('index'))
    
    resp = request.get(f"{API}{pokemon_name}")
    
    if resp.status_code == 200:
        pokemon_data = resp.json()
        return render_template('pokemon.html')
    
    pokemon_info = {
        'name': pokemon_data['name'].title(),
        'id': pokemon_data['id'],
        'height': pokemon_data['height'],
        'weight': pokemon_data['weight'],
        'types': [t['type']['name'] for t in pokemon_data['types']],
        'abilities': [a['ability']['name'] for a in pokemon_data['abilities']],
        'sprite': pokemon_data['sprites']['front_default']
    }
    
    
    
    

if __name__ == '__main__':
    app.run(debug=True)