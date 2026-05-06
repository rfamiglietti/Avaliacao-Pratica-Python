from flask import Flask, render_template, request
from logica_smr import analisar_velocidade

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/processar', methods=['POST'])
def processar():
    nome = request.form.get('nome')
    limite = float(request.form.get('limite'))
    jornada = float(request.form.get('jornada'))
    tempo = float(request.form.get('tempo'))
    paradas = int(request.form.get('paradas'))
    trechos_raw = request.form.get('trechos')
    
    # Processa a string de trechos para uma lista de floats
    quilometragens = [float(x.strip()) for x in trechos_raw.split(',') if x.strip()]
    distancia_total = sum(quilometragens)
    
    classificacao = analisar_velocidade(distancia_total, tempo)
    ganhou_premio = (distancia_total < limite) and (tempo <= jornada)

    return render_template('resultado.html', 
                           nome=nome, 
                           distancia=distancia_total, 
                           classe=classificacao, 
                           premio=ganhou_premio)

if __name__ == '__main__':
    app.run(debug=True)