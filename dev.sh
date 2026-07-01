#!/bin/bash

# Variável para encurtar a chamada base do Docker Compose local
COMPOSE="docker compose -f docker-compose.local.yml"

case "$1" in
    up)
        $COMPOSE up -d --build
        ;;
    down)
        $COMPOSE down
        ;;
    migrate)
        $COMPOSE run --rm django python manage.py migrate
        ;;
    makemigrations)
        $COMPOSE run --rm django python manage.py makemigrations
        ;;
    createsuperuser)
        $COMPOSE run --rm django python manage.py createsuperuser
        ;;
    precommit)
        $COMPOSE exec -T django ruff check --fix .
        $COMPOSE exec -T django black .
        ;;
    test)
        $COMPOSE run --rm django pytest
        ;;
    bash)
        $COMPOSE run --rm django bash
        ;;
    exec)
        shift
        $COMPOSE exec django "$@"
        ;;
    *)
        echo "Uso:"
        echo "  ./dev.sh up                 sobe o projeto"
        echo "  ./dev.sh down               derruba os containers do projeto"
        echo "  ./dev.sh migrate            roda as migracoes"
        echo "  ./dev.sh makemigrations     cria novas migracoes"
        echo "  ./dev.sh createsuperuser    cria um superusuario"
        echo "  ./dev.sh precommit          roda o pre-commit (ruff e black)"
        echo "  ./dev.sh test               roda os testes"
        echo "  ./dev.sh bash               abre terminal no container"
        echo "  ./dev.sh exec <comando>     roda um comando livre no container ativo"
        exit 1
        ;;
esac