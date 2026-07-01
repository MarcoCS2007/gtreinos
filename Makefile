# Nome do serviço no docker-compose.local.yml
SERVICE = django
COMPOSE = docker compose -f docker-compose.local.yml

.PHONY: up migrate makemigrations createsuperuser precommit test bash

up:
	$(COMPOSE) up --build

migrate:
	$(COMPOSE) run --rm $(SERVICE) python manage.py migrate

makemigrations:
	$(COMPOSE) run --rm $(SERVICE) python manage.py makemigrations

createsuperuser:
	$(COMPOSE) run --rm $(SERVICE) python manage.py createsuperuser

precommit:
	$(COMPOSE) exec -T $(SERVICE) ruff check --fix .
	$(COMPOSE) exec -T $(SERVICE) black .

test:
	$(COMPOSE) run --rm $(SERVICE) pytest

bash:
	$(COMPOSE) exec $(SERVICE) bash

# Atalho livre: make cmd="python manage.py shell"
.PHONY: %
%:
	$(COMPOSE) exec $(SERVICE) $(cmd)