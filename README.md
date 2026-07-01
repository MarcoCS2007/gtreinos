# GTreinos 🏋️‍♂️

GTreinos é um sistema web desenvolvido em **Django** para gestão e acompanhamento de rotinas de musculação. A plataforma atua como uma ponte entre **Professores** (Personal Trainers) e **Alunos**, facilitando a prescrição de treinos focados em hipertrofia e o registro de progressão de carga (como *top sets* e divisões específicas de treino).

Este projeto foi construído seguindo boas práticas de desenvolvimento back-end, utilizando a arquitetura do **Cookiecutter Django** para garantir escalabilidade, isolamento de ambiente com Docker e uma estrutura modularizada de aplicativos.

## 🚀 Funcionalidades

* **Autenticação e Perfis:** Sistema de login seguro (via `django-allauth`) com ramificação de perfis customizados:
  * **Professor:** Pode criar, deletar e gerenciar prescrições de exercícios.
  * **Aluno:** Visualiza os treinos do dia, registra a execução e monitora a carga atual.
* **Dashboard Dedicado:** Redirecionamento inteligente dependendo do perfil do usuário logado.
* **Gestão de Exercícios:** CRUD completo para a administração das rotinas de treino.

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3
* **Framework:** Django 
* **Banco de Dados:** PostgreSQL
* **Infraestrutura:** Docker & Docker Compose
* **Front-end:** HTML5, CSS3, Bootstrap 5
* **Gerenciamento de Tarefas:** Makefile

## ⚙️ Como executar o projeto localmente

Como o projeto está conteinerizado, a instalação é rápida e não polui o seu sistema operacional. Certifique-se de ter o **Docker** e o **Docker Compose** instalados na sua máquina.

### 1. Clone o repositório
```bash
git clone [https://github.com/MarcoCS2007/gtreinos.git](https://github.com/MarcoCS2007/gtreinos.git)
cd gtreinos
2. Suba os containers
O projeto utiliza um Makefile para simplificar os comandos do Docker. Para construir as imagens e subir o banco de dados e o servidor web, execute:

Bash
make up
(O servidor estará rodando, mas o banco de dados ainda estará vazio).

3. Aplique as Migrações
Em um novo terminal (ou parando o container atual), crie as tabelas no PostgreSQL:

Bash
make migrate
4. Crie um Superusuário (Opcional, para acessar o Admin)
Para gerenciar o sistema pelo painel nativo do Django:

Bash
make createsuperuser
5. Acesse o sistema
Abra o seu navegador e acesse:

Aplicação Principal: http://localhost:8000

Painel Administrativo: http://localhost:8000/admin/

🏗️ Estrutura do Projeto
gtreinos/core/ - Views e templates gerais (Dashboard principal).

gtreinos/users/ - Gerenciamento de usuários, autenticação e definição de perfis (Aluno/Professor).

gtreinos/exercicios/ - Lógica de criação, visualização e exclusão de treinos.

Desenvolvido como projeto prático de arquitetura back-end com Django.
