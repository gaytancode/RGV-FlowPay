import os
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Use environment variable for database if available, otherwise fallback to SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///empresa.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- MODELS ---
class CuentaBancaria(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre_banco = db.Column(db.String(100), nullable=False)
    numero_cuenta = db.Column(db.String(50), unique=True, nullable=False)
    saldo = db.Column(db.Numeric(10, 2), nullable=False)

class Gasto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    concepto = db.Column(db.String(200), nullable=False)
    monto_total = db.Column(db.Numeric(10, 2), nullable=False)
    monto_pendiente = db.Column(db.Numeric(10, 2), nullable=False)
    estado = db.Column(db.String(20), default='Pendiente') # Pendiente, Aprobado, Cancelado, Pagado

class Pago(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    gasto_id = db.Column(db.Integer, db.ForeignKey('gasto.id'), nullable=False)
    cuenta_id = db.Column(db.Integer, db.ForeignKey('cuenta_bancaria.id'), nullable=False)
    monto = db.Column(db.Numeric(10, 2), nullable=False)
    estado = db.Column(db.String(20), default='Pendiente') # Pendiente, Aprobado, Cancelado, Efectuado

# Initialize database tables
with app.app_context():
    db.create_all()

# --- ENDPOINTS / API REST (GET) ---
@app.route('/')
def home():
    return jsonify({"message": "RGV Treasury Management API is Running"}), 200

@app.route('/api/v1/gastos', methods=['GET'])
def get_gastos():
    gastos = Gasto.query.all()
    return jsonify([{
        "id": g.id,
        "concepto": g.concepto,
        "monto_total": float(g.monto_total),
        "monto_pendiente": float(g.monto_pendiente),
        "estado": g.estado
    } for g in gastos])

@app.route('/api/v1/cuentas-bancarias', methods=['GET'])
def get_cuentas():
    cuentas = CuentaBancaria.query.all()
    return jsonify([{
        "id": c.id,
        "nombre_banco": c.nombre_banco,
        "numero_cuenta": c.numero_cuenta,
        "saldo": float(c.saldo)
    } for c in cuentas])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
