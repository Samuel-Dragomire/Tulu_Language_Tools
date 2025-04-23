from flask import Blueprint, request, jsonify, render_template
from indic_transliteration.sanscript import transliterate, KANNADA, MALAYALAM, KOLKATA
import re

transliteration_bp = Blueprint('transliteration', __name__)

# Define the replacements for Latin to Kannada transliteration
replacements = [
    ('A', 'ā'), ('aa', 'ā'), ('I', 'ī'), ('ee', 'ī'), ('U', 'ū'),
    ('Ru', 'r̥'), ('oo', 'ū'), ('E', 'ē'), ('O', 'ō'), ('th', 't'), ('T', 'ṭ'),
    ('Th', 'ṭh'), ('D', 'ḍ'), ('Dh', 'ḍ'), ('N', 'ṇ'), ('sh', 'ś'),
    ('S', 'ś'), ('Sh', 'ṣ'), ('L', 'l̤'), ("ae", "e್"), ("ch", "c"), ('ou', 'au'), ('x', 'ks'), ('w', 'v'), ('f', 'ph'), ('z', 'jh')
]

pattern = r'([aāeēiīoōuūAEIOU])([ṇnNmM])([bcdfghjklpqrstvwxzṭḍl̤ṣśBCDFGHJKLMNPQRSTVWXZ])'

def replace_nm(text):
    return re.sub(pattern, r'\1ṃ\3', text)

def replace_zero_with_n(text):
    # Replace all instances of '0' with 'ṃ' and 'l̤' with 'ḷ' in the text
    text = text.replace('0', 'ṃ')  # Replace '0' with 'ṃ'
    text = text.replace('l̤', 'ḷ')  # Replace 'l̤' with 'ḷ'
    return text

def apply_replacements(text):
    for old, new in replacements:
        text = text.replace(old, new)
    text = re.sub(pattern, r'\1ṃ\3', text)
    return text

def ae_replace(text):
    text = text.replace("ೆ್", "e")
    return text

# def J_replace(text):
    # text = text.replace("െ್", "J")
    # text = text.replace("െ്", "J")
    # return text

def J_replace(text):

    replaceJ = {
        "ല്Jല": "𑙄ല്ല",
        "ത്Jര": "𑙄ത്ര",
        "ത്തെ്": "𑙄ത്ത",
        "ല്തെ്": "𑙄ല്ത",
        "പ്Jപ": "𑙄പ്പ",
        "ഡ്Jഡ": "𑙄ഡ്ഡ",
        "ഗ്Jഗ": "𑙄ഗ്ഗ",
        "മ്Jമ": "𑙄മ്മ",
        "ര്Jമ": "𑙄ര്മ",
        "ര്Jഗ": "𑙄ര്ഗ",
        "ണ്ണെ്": "𑙄ണ്ണ",
        "ദ്മെ്": "𑙄ദ്മ",
        "യ്പെ്": "𑙄യ്പ"
    }
    
    pattern = '|'.join(re.escape(key) for key in replaceJ.keys()) 
    text = re.sub(pattern, lambda match: replaceJ[match.group(0)], text)

    text = re.sub(r"(.{1})െ്", r"𑙄\1", text)
    return text


def U_replace(text):
    # Creating dictionary for specific replacements
    replace = {
        "ല്ലെ്": "𑙄ല്ല",
        "ത്രെ്": "𑙄ത്ര",
        "ത്തെ്": "𑙄ത്ത",
        "ല്തെ്": "𑙄ല്ത",
        "പ്പെ്": "𑙄പ്പ",
        "ഡ്ഡെ്": "𑙄ഡ്ഡ",
        "ഗ്ഗെ്": "𑙄ഗ്ഗ",
        "മ്മെ്": "𑙄മ്മ",
        "ര്മെ്": "𑙄ര്മ",
        "ര്ഗെ്": "𑙄ര്ഗ",
        "ണ്ണെ്": "𑙄ണ്ണ",
        "ദ്മെ്": "𑙄ദ്മ",
        "യ്പെ്": "𑙄യ്പ"
    }
    
    pattern = '|'.join(re.escape(key) for key in replace.keys()) 
    text = re.sub(pattern, lambda match: replace[match.group(0)], text) 
    
    # Applying the last substitution for any generic case
    text = re.sub(r"([അ-ഹ])(?![അ-ഹ])(െ്)", r"𑙄\1", text)
    
    return text

def period_replace(text):
    text = text.replace("।", ".")
    return text

def reverse_replacements(text):
    for old, new in replacements:
        text = text.replace(new, old)
    return text

@transliteration_bp.route('/')
def transliteration_home():
    return render_template('trans.html')

@transliteration_bp.route('/transliterate', methods=['GET', 'POST'])
def transliterate_text():
    if request.method == 'GET':
        return "This route is for transliteration. Use POST to send data."

    data = request.json
    text = data.get('text')
    transliteration_type = data.get('type')

    if transliteration_type == 'kn_to_lat':
        text = ae_replace(text)
        text = transliterate(text, KANNADA, KOLKATA)
        transliterated_text = replace_zero_with_n(text)
    elif transliteration_type == 'kn_to_tu':
        transliterated_text = transliterate(text, KANNADA, MALAYALAM)
        transliterated_text = U_replace(transliterated_text)
    elif transliteration_type == 'lat_to_kn':
        text_with_replacements = apply_replacements(text)
        transliterated_text = transliterate(text_with_replacements, KOLKATA, KANNADA)
        transliterated_text = period_replace(transliterated_text)
    elif transliteration_type == 'lat_to_tu':
        text_with_replacements = apply_replacements(text)
        transliterated_text = transliterate(text_with_replacements, KOLKATA, KANNADA)
        transliterated_text = period_replace(transliterated_text)
        transliterated_text = transliterate(transliterated_text, KANNADA, MALAYALAM)
        transliterated_text = U_replace(transliterated_text)
    elif transliteration_type == 'tu_to_kn':
        transliterated_text = transliterate(text, MALAYALAM, KANNADA)
    elif transliteration_type == 'tu_to_lat':
        text = transliterate(text, MALAYALAM, KOLKATA)
        transliterated_text = replace_zero_with_n(text)
    else:
        transliterated_text = 'Invalid transliteration type'

    return jsonify({'transliterated_text': transliterated_text})