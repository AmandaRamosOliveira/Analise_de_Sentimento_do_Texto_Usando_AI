from flask import Flask, request, render_template
from transformers import pipeline
app = Flask(__name__)

analisador = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")

def analisar_sentimento(frase):
    resultado = analisador(frase)
    
    label = resultado[0]['label']  
    
    estrelas = int(label[0])
    
    if estrelas >= 4:
        return "Positivo"
    elif estrelas == 3:
        return "Neutro"
    else:
        return "Negativo"
   

@app.route("/", methods=["GET", "POST"])
def index():
    classificacao = None
    frase = ""
    if request.method == "POST":
        frase = request.form.get("frase", "")
        if frase:
            classificacao = analisar_sentimento(frase)
    
    return render_template("index.html", frase=frase, classificacao=classificacao)

if __name__ == "__main__":
  app.run(debug=True)