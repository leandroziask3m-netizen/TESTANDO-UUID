# Django Login API

Projeto simples em Django com API de login por nome de usuário e senha, retornando um token de acesso.

## Funcionalidades

- Front-end simples em Django para login visual
- API `POST /api/token/` que retorna um token de acesso
- Autenticação por token com Django REST Framework
- `.env` para segredos e configurações sensíveis
- `.github/workflows/ci.yml` pronto para testes e segurança

## Como usar

1. Crie um ambiente Python e ative-o.
2. Instale as dependências:
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Copie `.env.example` para `.env` e ajuste `SECRET_KEY`.
4. Execute as migrações:
   ```bash
   python manage.py migrate
   ```
5. Crie um usuário Django:
   ```bash
   python manage.py createsuperuser
   ```
6. Inicie o servidor:
   ```bash
   python manage.py runserver
   ```
7. Acesse no navegador: `http://localhost:8000/`

## Segurança

- `.env` está listado no `.gitignore`
- `SECRET_KEY` é lido de variável de ambiente
- `DEBUG` padrão é `False`
- Configurações de segurança de sessão e CSRF ativadas para produção
- Workflow CI sem credenciais expostas
