from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# ---------- Conexão com o Banco (MySQL via Docker) ----------
def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",      # Se o Flask estiver fora do Docker
            user="admin",
            password="admin123",
            database="loja_flask",
            port=3306
        )
        return conn
    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None


# ---------- Inicialização do Banco ----------
def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS Pedido")
    cursor.execute("DROP TABLE IF EXISTS Cliente")

    cursor.execute("""
        CREATE TABLE Cliente (
            idCliente INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            telefone VARCHAR(20)
        )
    """)

    cursor.execute("""
        CREATE TABLE Pedido (
            idPedido INT AUTO_INCREMENT PRIMARY KEY,
            item VARCHAR(100),
            data DATE NOT NULL,
            total DECIMAL(10,2) NOT NULL,
            idCliente INT,
            FOREIGN KEY (idCliente) REFERENCES Cliente(idCliente)
        )
    """)

    cursor.executemany("""
        INSERT INTO Cliente (nome, email, telefone) VALUES (%s, %s, %s)
    """, [
        ('Ana Silva', 'ana.silva@email.com', '(21) 99999-1111'),
        ('Bruno Costa', 'bruno.costa@email.com', '(22) 98888-2222'),
        ('Carla Souza', 'carla.souza@email.com', '(24) 97777-3333')
    ])

    cursor.executemany("""
        INSERT INTO Pedido (data, item, total, idCliente) VALUES (%s, %s, %s, %s)
    """, [
        ('2025-10-05', 'Smartphone', 600.00, 1),
        ('2025-10-06', 'TV', 500.50, 1),
        ('2025-10-07', 'Bicicleta', 320.00, 2),
        ('2025-10-08', 'Relógio', 210.75, 3)
    ])

    conn.commit()
    conn.close()


# ---------- Rotas ----------
@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT 
            c.idCliente, c.nome, c.email, c.telefone,
            p.idPedido, p.data, p.item, p.total
        FROM Cliente c
        LEFT JOIN Pedido p ON c.idCliente = p.idCliente
        ORDER BY c.idCliente
    """)
    pedidos = cursor.fetchall()
    conn.close()
    return render_template("index.html", pedidos=pedidos)


# ---------- Cliente ----------
@app.route("/cliente/add", methods=["GET", "POST"])
def add_cliente():
    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Cliente (nome, email, telefone) VALUES (%s, %s, %s)", (nome, email, telefone))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    return render_template("add_cliente.html")


@app.route("/cliente/edit/<int:id>", methods=["GET", "POST"])
def edit_cliente(id):
    conn = get_connection()
    cursor = conn.cursor()
    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        cursor.execute("UPDATE Cliente SET nome=%s, email=%s, telefone=%s WHERE idCliente=%s", (nome, email, telefone, id))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    cursor.execute("SELECT * FROM Cliente WHERE idCliente=%s", (id,))
    cliente = cursor.fetchone()
    conn.close()
    return render_template("edit_cliente.html", cliente=cliente)


@app.route("/cliente/delete/<int:id>")
def delete_cliente(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Pedido WHERE idCliente=%s", (id,))
    cursor.execute("DELETE FROM Cliente WHERE idCliente=%s", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


# ---------- Pedido ----------
@app.route("/pedido/add", methods=["GET", "POST"])
def add_pedido():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT idCliente, nome FROM Cliente")
    clientes = cursor.fetchall()
    if request.method == "POST":
        item = request.form["item"]
        data = request.form["data"]
        total = float(request.form["total"])
        idCliente = int(request.form["idCliente"])
        cursor.execute("INSERT INTO Pedido (item, data, total, idCliente) VALUES (%s, %s, %s, %s)", (item, data, total, idCliente))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    conn.close()
    return render_template("add_pedido.html", clientes=clientes)


@app.route("/pedido/edit/<int:id>", methods=["GET", "POST"])
def edit_pedido(id):
    conn = get_connection()
    cursor = conn.cursor()
    if request.method == "POST":
        item = request.form["item"]
        data = request.form["data"]
        total = float(request.form["total"])
        cursor.execute("UPDATE Pedido SET item=%s, data=%s, total=%s WHERE idPedido=%s", (item, data, total, id))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    cursor.execute("SELECT * FROM Pedido WHERE idPedido=%s", (id,))
    pedido = cursor.fetchone()
    conn.close()
    return render_template("edit_pedido.html", pedido=pedido)


@app.route("/pedido/delete/<int:id>")
def delete_pedido(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Pedido WHERE idPedido=%s", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


# ---------- Execução ----------
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
