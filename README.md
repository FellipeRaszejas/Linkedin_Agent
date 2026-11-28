# LinkedIn AI Agent

Aplicação web pessoal para auxiliar na criação, revisão e publicação
de conteúdos profissionais no LinkedIn com suporte de inteligência
artificial.

## Objetivo

Transformar informações fornecidas pelo usuário em publicações
profissionais em inglês, respeitando uma identidade global de escrita
e estilos específicos por categoria.

A publicação depende obrigatoriamente de aprovação explícita do usuário.

## Funcionalidades planejadas

- Criação de conteúdo por conversa.
- Perfil global de escrita.
- Estilos específicos por categoria.
- Suporte opcional a imagens.
- Geração e revisão de publicações.
- Histórico e versionamento de conteúdo.
- Aprovação humana antes da publicação.
- Integração oficial com o LinkedIn, sujeita às permissões disponíveis.

## Tecnologias

### Backend
- Python
- FastAPI
- LangGraph
- Pydantic
- SQLAlchemy

### Frontend
- React
- TypeScript

### Persistência
- PostgreSQL

### Testes
- Pytest

## Arquitetura

O projeto será desenvolvido inicialmente como um monólito modular,
com separação entre API, domínio, aplicação, infraestrutura e agente.

## Documentação

- [Relatório do projeto](Relatorio.md)
- [Explicação do Git Ignore](Explicações/gitignore.md)
- [Explicação do ambiente virtual](Explicações/venv.md)

## Status

Em desenvolvimento. As tecnologias e funcionalidades estão sendo
implementadas e validadas incrementalmente.
