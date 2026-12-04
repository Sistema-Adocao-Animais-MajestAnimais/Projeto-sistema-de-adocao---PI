🐾 MajestAnimais

<h1 align="center">MajestAnimais</h1>

<p align="center">
  <strong>Conectando animais a novos lares!</strong>
</p>

<p align="center">
  Plataforma web desenvolvida para facilitar a adoção responsável de animais, aproximando pessoas interessadas em adotar de instituições de proteção animal.
</p>

<p align="center">
  <!-- IMAGEM DE CAPA -->
</p>

🛠️ Linguagens e tecnologias









📑 Índice

Sobre o Projeto

Status do Projeto

Funcionalidades

Demonstração da Aplicação

Acesso ao Projeto

Tecnologias Utilizadas

Como Utilizar o Projeto

Estrutura do Projeto

Pessoas Desenvolvedoras

Pessoas Contribuidoras

Licença

Conclusão

🐶 Sobre o Projeto

O MajestAnimais é uma plataforma web desenvolvida com o objetivo de facilitar o processo de adoção de animais, aproximando pessoas interessadas em adotar de instituições de proteção animal (ONGs).

A plataforma permite que os usuários pesquisem animais disponíveis para adoção, conheçam as instituições cadastradas e agendem visitas para conhecer os animais. Além disso, as instituições podem realizar o cadastro e o gerenciamento dos animais disponíveis para adoção.

O projeto busca tornar o processo de adoção mais acessível e organizado, contribuindo para a conexão entre animais que precisam de um lar e pessoas interessadas em oferecer um novo lar a eles.

📊 Status do Projeto



O projeto MajestAnimais encontra-se concluído, com suas principais funcionalidades implementadas e a documentação organizada.

✨ Funcionalidades

O MajestAnimais possui funcionalidades voltadas ao gerenciamento de usuários, instituições, animais e à comunicação entre pessoas interessadas em adotar e ONGs.

👤 Gerenciamento de usuários

Cadastro de usuários: permite que pessoas interessadas em adotar criem uma conta na plataforma.

Login: permite que usuários cadastrados acessem a plataforma por meio de suas credenciais.

Perfil do usuário: disponibiliza informações relacionadas à conta do usuário.

🏢 Gerenciamento de instituições

Cadastro de instituições: permite o registro de ONGs e instituições de proteção animal.

Pesquisa de instituições: possibilita encontrar instituições cadastradas na plataforma.

Perfil da instituição: apresenta informações sobre as instituições cadastradas.

🐕 Gerenciamento de animais

Cadastro de animais: permite que as instituições cadastradas adicionem animais disponíveis para adoção.

Gerenciamento de animais: possibilita editar e remover os animais cadastrados.

Pesquisa de animais: possibilita pesquisar animais disponíveis para adoção.

Perfil do animal: apresenta informações e características dos animais disponíveis para adoção.

📅 Agendamento de visitas

Agendamento de visitas: permite que os usuários solicitem visitas às instituições para conhecer os animais.

Gerenciamento de agendamentos: permite acompanhar os agendamentos realizados.

💬 Comunicação e notificações

Mensagens: possibilita a comunicação entre usuários e instituições.

Notificações: permite que os usuários acompanhem avisos e atualizações relacionados às atividades da plataforma.

🖥️ Demonstração da Aplicação

A seguir, são apresentadas capturas de tela das principais interfaces do MajestAnimais, demonstrando a organização visual e as funcionalidades da plataforma.

🔐 Login



🏠 Página inicial



🐾 Pesquisa de animais



🐶 Perfil do animal



📝 Cadastro de usuário



📅 Agendamento de visitas



🔔 Notificações

<!-- Inserir imagem da tela de notificações -->

💬 Mensagens

<!-- Inserir imagem da tela de mensagens -->

🏢 Pesquisa de instituições

<!-- Inserir imagem da pesquisa de instituições -->

🔗 Acesso ao Projeto

O código-fonte do MajestAnimais está disponível publicamente no GitHub.

Repositório: Projeto MajestAnimais

💻 Tecnologias Utilizadas

As seguintes tecnologias e ferramentas foram utilizadas durante o desenvolvimento do projeto:

Tecnologia

Descrição

Python

Linguagem utilizada no desenvolvimento da lógica do sistema.

Django

Framework utilizado no desenvolvimento do back-end e gerenciamento das funcionalidades.

HTML5

Utilizado para estruturar as páginas da aplicação.

CSS3

Utilizado para a estilização e organização visual das páginas.

JavaScript

Utilizado para adicionar interatividade às páginas.

SQLite

Banco de dados utilizado para armazenar as informações da aplicação.

Git

Utilizado para o controle de versões do projeto.

GitHub

Utilizado para hospedagem do código-fonte e gerenciamento do desenvolvimento.

⚙️ Como Utilizar o Projeto

Para executar o MajestAnimais em sua máquina, siga as instruções abaixo.

📋 Pré-requisitos

Antes de iniciar, é necessário possuir:

Python instalado;

Git instalado;

Visual Studio Code ou outro editor de código;

Terminal ou PowerShell.

1. Clonar o repositório

Abra o terminal e execute:

git clone https://github.com/guilherme-elias-39/Projeto-sistema-de-adocao---PI.git

2. Entrar na pasta do projeto

cd Projeto-sistema-de-adocao---PI

3. Criar o ambiente virtual

python -m venv venv

4. Ativar o ambiente virtual

No Windows, utilizando PowerShell:

.\venv\Scripts\Activate.ps1

5. Instalar as dependências

pip install -r requirements.txt

6. Aplicar as migrações do banco de dados

python manage.py migrate

7. Iniciar o servidor

python manage.py runserver

8. Acessar a aplicação

Abra o navegador e acesse o endereço:

http://127.0.0.1:8000/

A aplicação estará disponível localmente para utilização.

📁 Estrutura do Projeto

O projeto está organizado seguindo a estrutura de uma aplicação Django, separando as configurações, funcionalidades, arquivos estáticos e templates.

Projeto-sistema-de-adocao---PI/
│
├── configuracao/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── core/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── media/
├── manage.py
├── requirements.txt
└── README.md

👥 Pessoas Desenvolvedoras

O projeto foi desenvolvido por:

Francisco Guilherme Alves Elias

Luma Maria Andrade Bandeira

🤝 Pessoas Contribuidoras

O desenvolvimento do MajestAnimais contou com a colaboração dos integrantes responsáveis pelo planejamento, implementação das funcionalidades, organização do sistema e documentação do projeto.

📄 Licença

Este projeto está licenciado sob a Licença MIT.

Isso significa que o código pode ser utilizado, copiado, modificado e distribuído, desde que os avisos de direitos autorais e os termos da licença sejam preservados.

💚 Conclusão

O desenvolvimento do MajestAnimais possibilitou a criação de uma plataforma voltada à facilitação do processo de adoção de animais, aproximando pessoas interessadas em adotar de instituições de proteção animal.

Ao longo do projeto, foram desenvolvidas funcionalidades que permitem o cadastro de usuários e instituições, a divulgação de animais disponíveis para adoção, a pesquisa de animais, o agendamento de visitas e a comunicação entre usuários e instituições.

Além de atender ao objetivo proposto, o projeto proporcionou aos integrantes a oportunidade de colocar em prática os conhecimentos adquiridos durante o curso, especialmente no desenvolvimento web, na utilização do framework Django e no trabalho colaborativo.

<p align="center">
  <strong>MajestAnimais — Conectando animais a novos lares! 🐾</strong>
</p>  


<h1 align="center"> MajestAnimais </h1> 

IMAGEM AQUI

Linguagens utilizadas
![CSS](https://img.shields.io/badge/CSS-42.7%25-1572B6?logo=css3&logoColor=white)
![HTML](https://img.shields.io/badge/HTML-33.2%25-E34F26?logo=html5&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-12.5%25-F7DF1E?logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-11.6%25-3776AB?logo=python&logoColor=white)


# Índice  
* [Título e Imagem de capa](#Título-e-Imagem-de-capa) 
* [Badges](#badges) 
* [Índice](#índice) 
* [Descrição do Projeto](#descrição-do-projeto) 
* [Status do Projeto](#status-do-Projeto) 
* [Funcionalidades e Demonstração da Aplicação](#funcionalidades-e-demonstração-da-aplicação) 
* [Acesso ao Projeto](#acesso-ao-projeto) 
* [Tecnologias utilizadas](#tecnologias-utilizadas) 
* [Pessoas Contribuidoras](#pessoas-contribuidoras) 
* [Pessoas Desenvolvedoras do Projeto](#pessoas-desenvolvedoras) 
* [Licença](#licença) 
* [Conclusão](#conclusão)



## Sobre o projeto
O MajestAnimais é uma plataforma web desenvolvida com o objetivo de facilitar o processo de adoção de animais, aproximando pessoas interessadas em adotar de instituições de proteção animal (ONGs).

A plataforma permite que os usuários pesquisem animais disponíveis para adoção, conheçam as instituições cadastradas e agendem visitas para conhecer os animais. Além disso, as instituições podem realizar o cadastro e o gerenciamento dos animais disponíveis para adoção.

O projeto busca tornar o processo de adoção mais acessível e organizado, contribuindo para a conexão entre animais que precisam de um lar e pessoas interessadas em oferecer um novo lar a eles.


## Status do Projeto

Concluído

O projeto MajestAnimais encontra-se finalizado, com suas funcionalidades principais implementadas e a documentação organizada.


## Tecnologias utilizadas

- Python
- Django
- HTML
- CSS
- JavaScript


## Funcionalidades

O MajestAnimais possui as seguintes funcionalidades:

Cadastro de usuários: permite que pessoas interessadas em adotar criem uma conta na plataforma.

Cadastro de instituições: permite o registro de ONGs e instituições de proteção animal.

Cadastro de animais: permite que as instituições cadastradas adicionem e gerenciem animais disponíveis para adoção.

Pesquisa de animais: possibilita pesquisar animais disponíveis para adoção.

Pesquisa de instituições: permite encontrar instituições cadastradas na plataforma.

Perfil do animal: apresenta informações sobre os animais disponíveis para adoção.

Agendamento de visitas: permite que os usuários agendem visitas às instituições para conhecer os animais.

Mensagens: possibilita a comunicação entre usuários e instituições.

Gerenciamento de agendamentos: permite acompanhar os agendamentos realizados.

Login: permite que usuários cadastrados acessem a plataforma por meio de suas credenciais.
### Login
![Tela de login](imagens/login.png)

Notificações: permite que os usuários acompanhem avisos e atualizações relacionados às atividades da plataforma.


## Demonstração da Aplicação

### Página inicial
![Página inicial](imagens/pagina-inicial.png)

### Pesquisa de animais
![Pesquisa de animais](imagens/pesquisa-pets.png)

### Perfil do animal
![Perfil do animal](imagens/perfil-animal.png)

### Cadastro de usuário
![Cadastro de usuário](imagens/cadastro-usuario.png)

### Agendamento de visitas
![Agendamento de visitas](imagens/agendamento.png)



Acesso ao Projeto

O código-fonte do MajestAnimais está disponível no GitHub.
Acessar repositório MajestAnimais


## Tecnologias Utilizadas

As seguintes tecnologias e ferramentas foram utilizadas no desenvolvimento do projeto MajestAnimais:

Python: linguagem utilizada no desenvolvimento da lógica do sistema.

Django: framework utilizado para o desenvolvimento do back-end e gerenciamento das funcionalidades.

HTML5: utilizado para estruturar as páginas da aplicação.

CSS3: utilizado para a estilização e organização visual das páginas.

JavaScript: utilizado para adicionar interatividade às páginas.

SQLite: banco de dados utilizado para armazenar as informações da aplicação.

Git e GitHub: utilizados para o controle de versão e gerenciamento do código-fonte do projeto.



## Desenvolvedores

- Francisco Guilherme Alves Elias
- Luma Maria Andrade Bandeira


## Licença

Este projeto está licenciado sob a licença MIT. Isso significa que o código pode ser utilizado, copiado, modificado e distribuído, desde que os avisos de direitos autorais e os termos da licença sejam preservados.

## Conclusão

O desenvolvimento do MajestAnimais possibilitou a criação de uma plataforma voltada à facilitação do processo de adoção de animais, aproximando pessoas interessadas em adotar de instituições de proteção animal.

Ao longo do projeto, foram desenvolvidas funcionalidades que permitem o cadastro de usuários e instituições, a divulgação de animais disponíveis para adoção, a pesquisa de animais, o agendamento de visitas e a comunicação entre usuários e instituições.

Além de atender ao objetivo proposto, o projeto proporcionou aos integrantes a oportunidade de colocar em prática os conhecimentos adquiridos durante o curso, especialmente no desenvolvimento web, na utilização do framework Django e no trabalho colaborativo.


Como utilizar o projeto

Para utilizar o MajestAnimais em sua máquina, siga as instruções abaixo.

1. Clonar o repositório

Abra o terminal e execute:

git clone https://github.com/guilherme-elias-39/Projeto-sistema-de-adocao---PI.git

2. Entrar na pasta do projeto

cd Projeto-sistema-de-adocao---PI

3. Criar o ambiente virtual

python -m venv venv

4. Ativar o ambiente virtual

No Windows:

venv\Scripts\activate

5. Instalar as dependências

pip install -r requirements.txt

6. Aplicar as migrações

python manage.py migrate

7. Iniciar o servidor

python manage.py runserver

8. Acessar a aplicação

Abra o navegador e acesse:

http://127.0.0.1:8000/


