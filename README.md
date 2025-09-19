# 🏢 Sistema de Controle de Produtos

![Django](https://img.shields.io/badge/Django-5.1.3-green.svg)
![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

Sistema web fullstack desenvolvido em Django para controle de produtos com autenticação robusta, controle de acesso por grupos e API RESTful completa.

## 🚀 Funcionalidades

### ✅ Sistema de Autenticação
- 🔐 Cadastro personalizado com Nome, E-mail e Senha
- 🔑 Login/Logout seguro com Django Authentication
- 👥 Sistema de grupos: **Analista** e **Supervisor**
- 🛡️ Controle de acesso baseado em permissões

### ✅ Gestão de Produtos
- 📦 CRUD completo de produtos
- 🔍 Busca dinâmica por nome
- 💰 Controle de preços e estoque
- 📊 Rastreabilidade por usuário
- 📅 Histórico de criação

### ✅ Interface Moderna
- 📱 Design responsivo com Bootstrap 5
- ♿ Totalmente acessível (WCAG compliance)
- 🎨 Interface intuitiva e moderna
- 💬 Feedback visual com mensagens

### ✅ API RESTful
- 🌐 Endpoint `/api/produtos/` completo
- 🔒 Autenticação obrigatória
- 📄 Documentação automática
- 🔄 Serialização JSON otimizada

## 🛠️ Tecnologias Utilizadas

- **Backend**: Django 5.1.3, Django REST Framework
- **Frontend**: Bootstrap 5, HTML5, CSS3
- **Banco de Dados**: SQLite (desenvolvimento), PostgreSQL (produção)
- **Autenticação**: Django Authentication System
- **API**: Django REST Framework

## 📋 Pré-requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)
- Git

## ⚡ Instalação Rápida

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/controle-produtos.git
cd controle-produtos
```

### 2. Crie e ative o ambiente virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure o banco de dados
```bash
python manage.py migrate
```

### 5. Crie um superusuário
```bash
python manage.py createsuperuser
```

### 6. Execute o servidor
```bash
python manage.py runserver
```

🎉 **Pronto!** Acesse http://127.0.0.1:8000/

## 🔧 Configuração dos Grupos

### 1. Acesse o Django Admin
- URL: http://127.0.0.1:8000/admin/
- Faça login com o superusuário

### 2. Crie os grupos de permissão

#### Grupo "Analista"
- **Permissões**:
  - `produtos | produto | Can view produto`
  - `produtos | produto | Can add produto`

#### Grupo "Supervisor"  
- **Permissões**:
  - `produtos | produto | Can view produto`
  - `produtos | produto | Can add produto`
  - `produtos | produto | Can change produto`
  - `produtos | produto | Can delete produto`

### 3. Atribua usuários aos grupos
1. Vá em **Users** no Django Admin
2. Selecione um usuário
3. Adicione o grupo desejado na seção **Groups**
4. Salve as alterações

## 🌐 URLs do Sistema

| Funcionalidade | URL | Descrição |
|---|---|---|
| **Página Principal** | `/` | Dashboard principal |
| **Login** | `/accounts/login/` | Página de login |
| **Cadastro** | `/accounts/register/` | Registro de novos usuários |
| **Produtos** | `/produtos/` | Lista e gestão de produtos |
| **API** | `/api/produtos/` | Endpoint da API RESTful |
| **Admin** | `/admin/` | Painel administrativo |

## 📱 Screenshots

### Dashboard Principal
Interface limpa e moderna com navegação intuitiva.

### Lista de Produtos
Tabela responsiva com busca e ações baseadas em permissões.

### Formulários
Formulários acessíveis com validação em tempo real.

## 🧪 Como Testar

### 1. Teste de Autenticação
```bash
# Acesse /accounts/register/ e crie uma conta
# Faça login em /accounts/login/
```

### 2. Teste de Permissões
```bash
# Crie usuários com diferentes grupos
# Verifique as diferenças na interface
```

### 3. Teste da API
```bash
# Com usuário logado, acesse /api/produtos/
# Verifique o retorno JSON
```

## 🏗️ Estrutura do Projeto