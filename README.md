# 🎨 Removedor de Fundo com IA

Aplicação web moderna para remoção de fundo de imagens utilizando Inteligência Artificial, desenvolvida com Python, Flask e rembg.

O projeto simula a estrutura de um SaaS real, com processamento 100% em memória, frontend dinâmico e arquitetura organizada.

---

## 🚀 Demonstração

![Screenshot da Aplicação](assets/screenshot.png)

Fluxo da aplicação:
Upload da imagem → IA remove o fundo → Preview instantâneo → Download automático.

---

## 🧠 Tecnologias Utilizadas

- Python
- Flask
- rembg (remoção de fundo com IA)
- ONNX Runtime (com suporte a GPU)
- HTML5
- CSS3
- JavaScript (Vanilla JS)

---

## ✨ Funcionalidades

- Upload de imagens
- Remoção automática de fundo com IA
- Processamento 100% em memória (BytesIO)
- Preview da imagem processada
- Download automático
- Interface moderna
- Nenhum armazenamento de arquivos no servidor

---

## 🏗️ Estrutura do Projeto

bg-remove-saas/

├── app.py  
├── requirements.txt  
├── README.md  
├── .gitignore  

├── templates/  
│   └── index.html  

└── static/  
    ├── css/  
    │   └── style.css  
    └── js/  
        └── main.js  

---

## 🖥️ Como Executar Localmente

1) Clonar o repositório

git clone https://github.com/wsantl/bg-remove-saas.git  
cd bg-remove-saas  

2) Criar ambiente virtual

python -m venv venv  
venv\Scripts\activate  (Windows)

3) Instalar dependências

pip install -r requirements.txt  

4) Executar aplicação

python app.py  

Acesse no navegador:

http://127.0.0.1:5000  

---

## ⚡ Suporte a GPU (Opcional)

Caso possua placa NVIDIA compatível com CUDA:

pip install onnxruntime-gpu  

Certifique-se de que os drivers CUDA estão instalados corretamente.

---


## 📌 Objetivo do Projeto

Este projeto demonstra:

- Organização e arquitetura limpa com Flask
- Integração de Inteligência Artificial
- Processamento de arquivos em memória
- Comunicação assíncrona frontend/backend
- Estrutura pensada para evoluir para SaaS real

---

## 📜 Licença

Este projeto está sob a licença MIT.