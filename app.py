#Importando os Frameworks
from flask import Flask,jsonify,request
from flask_cors import CORS
from sklearn.linear_model import LinearRegression
import pandas as pd
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

tabela =create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)    
    
#Criar o modelo de ML
df = pd.read_csv("dataset_carros_usados_2.csv") 

modelo = LinearRegression()

X = df[["ano","quilometragem","motor","num_revisoes"]]

y = df["preco"]

modelo.fit(X,y)
#------------------------
app = Flask(__name__)
CORS(app)


#Criando a primeira rota e método
@app.route("/",methods=["GET"])
def inicio():
    return jsonify({
        "Status":"API online e funcionando corretamente!", 
        "Autor":"Fabio"
        
    })

@app.route("/prever",methods=["POST"])
def retorno():
    try:
        dados = request.get_json()
        carro = pd.DataFrame({
            "ano":[dados["ano"]],
            "quilometragem" :[dados["quilometragem"]],
            "motor" :[dados["motor"]],
            "num_revisoes" :[dados ["num_revisoes"]],
        }) 
        preco = modelo.predict(carro)[0]
        preco_fomatado = round(float(preco),2)
        
        registros = {
            "ano":dados["ano"],
            "quilometragem":dados["quilometragem"],
            "motor":dados["motor"],
            "num_revisoes":dados["num_revisoes"],
            "preco":preco_fomatado  
        }
        
        tabela.table("historico_previsoes").insert(registros).execute()
        
        
        
        
        
        return jsonify({
            
            "Preço":round(float(preco),2)
        })
    except Exception as erro:
        return jsonify({
            "erro":str(erro)
        }),400


if __name__ == "__main__":
    app.run(port=8000,host="0.0.0.0",debug=True)