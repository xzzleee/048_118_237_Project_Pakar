"""
app.py
Entry point aplikasi Flask Sistem Pakar Parasocial Relationship.

Cara menjalankan:
    pip install flask mysql-connector-python bcrypt
    python app.py
"""

from flask import Flask
from config.config import Config
from config.database import init_app

from routes.auth        import auth_bp
from routes.konsultasi  import konsultasi_bp
from routes.hasil       import hasil_bp
from routes.riwayat     import riwayat_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(konsultasi_bp)
    app.register_blueprint(hasil_bp)
    app.register_blueprint(riwayat_bp)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
