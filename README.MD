# 🚗 Turbo Garagem - Calculador de Valor de Carros

Uma API de Inteligência Artificial para previsão de preços de carros usados baseada em histórico de mercado, integrada a uma interface web moderna e intuitiva.

🌐 **Acesse o app para testar:** [Turbo Garagem Preços](https://turbo-garagem-precos.lovable.app)

---

## 📌 Sobre o Projeto

Este projeto consiste em uma solução de ponta a ponta para avaliação de veículos seminovos e usados. Através de um modelo de Machine Learning, a aplicação analisa características cruciais do veículo e estima o seu preço justo de mercado de forma instantânea.

O ecossistema é dividido em duas partes:
1. **Back-end (API):** Construído em Python (Flask), responsável por carregar o modelo preditivo de dados, receber as requisições e retornar a precificação do automóvel.
2. **Front-end (Web App):** Interface de usuário responsiva e amigável desenvolvida na plataforma Lovable, conectada diretamente com a API.

---

## 🛠️ Tecnologias Utilizadas

### **API & Machine Learning**
* **Python 3.14+** — Linguagem base do projeto.
* **Flask** — Microframework para criação dos endpoints da API.
* **Pandas** — Manipulação e análise da base de dados de veículos.
* **Scikit-Learn** — Criação, treinamento e exportação do modelo de Machine Learning.
* **Gunicorn** — Servidor HTTP WSGI para produção (utilizado para o deploy no Render).

### **Interface Web**
* **Lovable.app** — Desenvolvimento rápido da interface web e componentes visuais modernos.

---

## ⚙️ Como Funciona a API

A API conta com rotas para verificar o status do servidor e realizar as predições de preços.

### **Endpoints**

#### **1. Verificar Status**
* **Rota:** `GET /`
* **Descrição:** Retorna se a API está online e operando normalmente.
* **Exemplo de Resposta:**
  ```json
  {
    "Resposta": "API online!!! 🚗"
  }
  Agradecimentos ao Professor Platini, Senai AMERICANA!