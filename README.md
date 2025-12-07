# 🔗 Encurtador de URL e Gerador de QR Code com Django-Ninja

Este é um projeto de um **serviço de encurtamento de URL** robusto, construído com **Django** e utilizando a biblioteca **Django-Ninja** para criar uma API rápida e moderna. Além de encurtar links, ele oferece recursos de rastreamento de cliques, geração de QR Code e gerenciamento de expiração de links.



## ✨ Funcionalidades

* **Encurtamento de URL:** Criação de tokens curtos personalizados ou automáticos para redirecionamento.
* **Redirecionamento Inteligente:** Redireciona o usuário para o link original (destino) a partir do token curto.
* **Expiração de Links:** Suporte para links expirados por tempo ou por um número máximo de cliques únicos.
* **Contagem de Cliques:** Rastreamento total e único (por endereço IP) de acessos ao link encurtado.
* **Atualização de Links:** Capacidade de modificar os links existentes e seus parâmetros.
* **Geração de QR Code:** Geração de um QR Code em PNG para cada link encurtado, facilitando o compartilhamento físico.

## 🛠️ Tecnologias Utilizadas

* **Python**
* **Django** (Framework Web)
* **Django-Ninja** (Para construir a API de forma declarativa e com tipagem)
* **Pillow / qrcode** (Para geração de QR Code)

## 🚀 Como Executar o Projeto (Guia Rápido)

### 1. Pré-requisitos

Certifique-se de ter o **Python** e o **pip** instalados.

### 2. Instalação das Dependências

Instale as bibliotecas necessárias para o projeto (assumindo que você tenha um arquivo `requirements.txt`):

```bash
pip install -r requirements.txt
pip install django django-ninja qrcode Pillow
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```