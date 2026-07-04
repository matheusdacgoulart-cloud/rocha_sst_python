from flask import Flask, render_template

app = Flask(__name__)

# =========================================================
# MÓDULO DO COLABORADOR (TOTEM & ESCUTA)
# =========================================================

# 👷 Login do Colaborador (Página Inicial Geral)
@app.route('/')
def login_colaborador():
    return render_template('colaborador/login.html')

# 👷 Menu Principal do Colaborador
@app.route('/menu')
def menu_colaborador():
    return render_template('colaborador/menu.html')

# 👷 Formulário de Triagem Diária de Saúde
@app.route('/formulario')
def formulario_colaborador():
    return render_template('colaborador/formulario.html')

# 🕵️ Portal de Escuta Ativa (Acompanhamento por Protocolo / Chat)
@app.route('/escuta')
def portal_escuta():
    return render_template('colaborador/portal-escuta.html')

# 🕵️ Formulário de Criação de Novo Relato Anônimo
@app.route('/criar-relato')
def criar_relato():
    return render_template('colaborador/escuta.html')


# =========================================================
# MÓDULO DO GESTOR (COCKPIT ADMINISTRATIVO)
# =========================================================

# 🔑 Login de Segurança do Gestor
@app.route('/admin')
def login_gestor():
    return render_template('gestor/login1.html')

# 📊 Dashboard Master de Análise
@app.route('/painel')
def painel():
    return render_template('gestor/painel.html')

# 🏥 Triagem de Saúde (Auditoria do Gestor)
@app.route('/checkins')
def checkins():
    return render_template('gestor/checkins.html')

# 📥 Inbox de Relatos (Fila de Atendimento do Gestor)
@app.route('/relatos')
def relatos():
    return render_template('gestor/relatos.html')

# 📝 Bloco de Notas Estratégico
@app.route('/notas')
def notas():
    return render_template('gestor/notas.html')

# 📖 Manual Técnico do Sistema (NR-1)
@app.route('/manual')
def manual():
    return render_template('gestor/manual.html')


if __name__ == '__main__':
    # Ativa o modo debug para o servidor reiniciar sozinho sempre que você salvar um arquivo
    app.run(debug=True) 