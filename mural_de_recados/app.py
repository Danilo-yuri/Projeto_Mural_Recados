from flask import Flask, request, jsonify, render_template
import sqlite3
from pathlib import Path
app = Flask(__name__)
DB = Path(__file__).with_name('recados.db')
def conectar():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c
with conectar() as c:
    c.execute('CREATE TABLE IF NOT EXISTS recados (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, mensagem TEXT NOT NULL, criado_em TEXT DEFAULT CURRENT_TIMESTAMP)')
def validar(d):
    if not isinstance(d, dict) or not isinstance(d.get('nome'), str) or not isinstance(d.get('mensagem'), str):
        return None
    n, m = d['nome'].strip(), d['mensagem'].strip()
    if not n or not m or len(n)>60 or len(m)>500: return None
    return n, m
@app.get('/')
def inicio(): return render_template('index.html')
@app.get('/api/recados')
def listar():
    with conectar() as c: return jsonify([dict(r) for r in c.execute('SELECT * FROM recados ORDER BY id DESC')])
@app.post('/api/recados')
def criar():
    dados = validar(request.get_json(silent=True))
    if dados is None: return jsonify(erro='Preencha nome (até 60 caracteres) e mensagem (até 500).'),400
    with conectar() as c:
        k = c.execute('INSERT INTO recados(nome,mensagem) VALUES (?,?)',dados).lastrowid
        return jsonify(dict(c.execute('SELECT * FROM recados WHERE id=?',(k,)).fetchone())),201
@app.put('/api/recados/<int:id>')
def editar(id):
    dados = validar(request.get_json(silent=True))
    if dados is None: return jsonify(erro='Dados inválidos.'),400
    with conectar() as c:
        r = c.execute('UPDATE recados SET nome=?, mensagem=? WHERE id=?',(*dados,id))
        if r.rowcount == 0: return jsonify(erro='Recado não encontrado.'),404
        return jsonify(dict(c.execute('SELECT * FROM recados WHERE id=?',(id,)).fetchone()))
@app.delete('/api/recados/<int:id>')
def excluir(id):
    with conectar() as c:
        r = c.execute('DELETE FROM recados WHERE id=?',(id,))
        if r.rowcount == 0: return jsonify(erro='Recado não encontrado.'),404
    return '',204
if __name__ == '__main__': app.run(debug=True)
