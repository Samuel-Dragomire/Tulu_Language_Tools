from flask import Flask, render_template
from flask_cors import CORS
import os

def create_app():
    app = Flask(
        __name__,
        static_folder='../static',  # Explicitly set the static folder
        template_folder='../templates'  # Explicitly set the templates folder
    )
    CORS(app)

    # Register blueprints
    from app.dictionary.routes import dictionary_bp
    from app.transliteration.routes import transliteration_bp

    app.register_blueprint(dictionary_bp, url_prefix='/dictionary')
    app.register_blueprint(transliteration_bp, url_prefix='/transliteration')

    # Define a route for the homepage
    @app.route('/')
    def home():
        return render_template('index.html')

    return app
