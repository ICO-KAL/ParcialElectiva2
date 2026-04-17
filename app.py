import os
from flask import Flask, jsonify


def create_app():
    app = Flask(__name__)

    @app.get('/')
    def home():
        return (
            '<h1>Hola Mundo CI/CD 🚀</h1>'
            '<p>Parcial final de DevOps con Flask, Docker, GitHub Actions y Render.</p>'
        )

    @app.get('/health')
    def health():
        return jsonify(status='ok')

    return app


app = create_app()


if __name__ == '__main__':
    port = int(os.getenv('PORT', '5000'))
    app.run(host='0.0.0.0', port=port)
