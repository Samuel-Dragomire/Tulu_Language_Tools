from flask import Blueprint, render_template, jsonify, request
import json
import os

dictionary_bp = Blueprint('dictionary', __name__)

# Load JSON file
with open(os.path.join('static', 'tulu_dictionary.json'), encoding='utf-8') as f:
    tulu_dict = json.load(f)

@dictionary_bp.route('/')
def index():
    return render_template('dictionary.html')

@dictionary_bp.route('/search', methods=['POST'])
def search():
    search_query = request.json.get('word', '').strip().lower()

    if not search_query:
        return jsonify({
            'exact_matches': [],
            'partial_matches': [],
            'error': 'Please enter a search term.'
        })

    exact_matches = []
    partial_matches = []

    for entry in tulu_dict:
        meaning = entry.get("Tulu meaning", "").lower()
        meaning_words = [word.strip() for word in meaning.split(',')]

        if search_query in meaning_words:
            exact_matches.append({
                "Tulu": entry["Tulu"],
                "Tulu meaning": entry["Tulu meaning"]
            })
        elif search_query in meaning:
            partial_matches.append({
                "Tulu": entry["Tulu"],
                "Tulu meaning": entry["Tulu meaning"]
            })

    max_results = 30
    exact_matches = exact_matches[:max_results]
    partial_matches = partial_matches[:max_results]

    return jsonify({
        'exact_matches': exact_matches,
        'partial_matches': partial_matches
    })