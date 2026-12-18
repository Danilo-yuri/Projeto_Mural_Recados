# Mural de Recados
Projeto didático de Programação Web Back End: front-end HTML/CSS/JavaScript, back-end Python/Flask e banco de dados SQLite.

## Recursos
Criar, listar, editar e excluir recados. Dados salvos em `recados.db` criado automaticamente.

## Executar no VS Code com Python instalado
Abra o terminal na pasta `mural_de_recados`.

No Windows (PowerShell):
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```
No Linux ou macOS:
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```
Acesse http://127.0.0.1:5000 no navegador.

## Rotas da API
- `GET /api/recados` lista os recados.
- `POST /api/recados` cria um recado com JSON `{"nome":"Ana","mensagem":"Olá!"}`.
- `PUT /api/recados/1` atualiza um recado com o mesmo JSON.
- `DELETE /api/recados/1` exclui o recado.

## Enviar para o GitHub já configurado
```bash
git status
git add .
git commit -m "Adiciona projeto Mural de Recados"
git push
```
Não é necessário repetir `git init` ou `git remote add origin` se o repositório já está configurado. O banco `recados.db`, `.env` e o ambiente `.venv` são ignorados pelo Git. Enviar o código ao GitHub não publica o servidor na internet.
