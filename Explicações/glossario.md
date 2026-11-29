# Glossário do LinkedIn AI Agent

Este glossário explica os termos usados no código e na documentação do projeto. Cada item indica se o conceito já aparece no código atual ou se ainda está planejado.

- **Em uso:** já aparece na implementação atual, ainda que de forma inicial.
- **Planejado:** aparece na visão do produto, mas ainda não foi implementado.

## Mapa rápido do sistema

O backend atual recebe requisições HTTP pela API FastAPI. A aplicação carrega configurações do ambiente e possui a rota `/health`. Há também uma configuração inicial de conexão PostgreSQL com SQLAlchemy e uma fábrica de sessões, mas ainda não existem tabelas nem operações de dados ligadas às rotas.

O agente de IA, o frontend e a integração com LinkedIn pertencem ao plano do produto; não estão implementados no código atual.

## Aplicação web e backend

### API — Em uso

Uma interface definida para que programas troquem dados. Neste projeto, o frontend poderá enviar mensagens ao backend, e o backend poderá responder com dados estruturados.

### HTTP — Em uso

Protocolo usado para a comunicação entre navegador e servidor. Uma requisição contém método, endereço e, às vezes, dados; a resposta contém um código de estado e um corpo.

### Endpoint — Em uso

Um endereço da API associado a uma operação. Exemplo: `GET /health` consulta se o serviço responde.

### FastAPI — Em uso

Framework Python usado para construir a API. No projeto, cria a aplicação e registra o roteador de saúde.

### Uvicorn — Em uso como dependência

Servidor ASGI que pode executar a aplicação FastAPI e receber conexões HTTP. Está declarado nas dependências; a configuração de execução ainda deve ser documentada no README.

### ASGI — Em uso indiretamente

Interface padrão entre servidores Python assíncronos e aplicações web. FastAPI e Uvicorn se comunicam por esse padrão.

### Rota — Em uso

Regra que associa um método HTTP e um caminho a uma função Python. Em `health.py`, `@router.get("/health")` registra a rota de saúde.

### `APIRouter` — Em uso

Objeto do FastAPI que agrupa rotas relacionadas para depois incluí-las na aplicação principal.

### Aplicação monolítica modular — Planejado

Uma aplicação implantada como unidade, mas organizada internamente em módulos com responsabilidades distintas. A proposta é evitar serviços distribuídos enquanto o sistema ainda é pequeno.

### Frontend — Planejado

Parte que roda no navegador e apresenta a interface ao usuário. O projeto prevê React e TypeScript; por enquanto, a pasta `frontend` não contém a aplicação.

## Python e organização do código

### Módulo

Um arquivo Python importável. Por exemplo, `health.py` é um módulo que define uma rota.

### Pacote Python

Um conjunto de módulos organizados em diretórios que podem ser importados. Os diretórios `app`, `core` e `api` representam áreas do pacote do backend.

### Importação

Instrução que permite usar código definido em outro módulo. `from app.core.config import get_settings` importa a função de configuração para `main.py`.

### Decorator — Em uso

Uma função que modifica ou registra outra função. `@router.get("/health")` informa ao FastAPI que a função abaixo atende aquela rota.

### Tipo ou type hint — Em uso

Anotação que descreve o tipo esperado ou retornado. Em `Generator[Session, None, None]`, a função indica que produz sessões de banco.

### Ambiente virtual (`venv`) — Em uso

Instalação isolada de Python e dependências para este projeto. A documentação em `venv.md` detalha criação e ativação.

### Dependência — Em uso

Biblioteca externa de que o projeto precisa. FastAPI, SQLAlchemy e o driver `psycopg` estão declarados em `pyproject.toml`.

### `pyproject.toml` — Em uso

Arquivo de configuração do projeto Python. Neste repositório identifica o pacote, a versão mínima de Python e as dependências.

## Configuração

### Variável de ambiente — Em uso

Valor fornecido fora do código para configurar o comportamento do programa. Exemplos são nome da aplicação, modo de execução e endereço do banco.

### Arquivo `.env` — Em uso local

Arquivo local que fornece variáveis de configuração. O código aponta para `backend/.env`; esse arquivo é ignorado pelo Git. Não compartilhe seus valores, pois podem conter credenciais.

### Pydantic Settings — Em uso

Biblioteca que carrega configurações e valida seus tipos. A classe `Settings` define os valores esperados pela aplicação.

### Validação — Em uso

Verificação de que os dados têm formato e valores aceitáveis. Por exemplo, `environment` é limitado a `development`, `testing` ou `production`.

### `env_prefix` — Em uso

Prefixo aplicado aos nomes de variáveis lidos pelo Pydantic Settings. Com `APP_`, campos como `database_url` são associados a nomes como `APP_DATABASE_URL`.

### `lru_cache` — Em uso

Decorador que guarda o resultado de uma função para reutilizá-lo. Aqui, evita recriar `Settings` sempre que `get_settings()` for chamado.

### Segredo

Informação privada, como senha ou chave de API. Deve ficar em configuração protegida e fora do código versionado. `.gitignore` reduz inclusões acidentais, mas não protege um segredo que já foi enviado ao Git.

## Banco de dados e persistência

### Persistência — Parcialmente preparada

Armazenamento que continua disponível depois que a execução do programa termina. A conexão com PostgreSQL está configurada, mas o sistema ainda não salva conversas ou publicações.

### PostgreSQL — Em uso como destino configurado

Sistema de gerenciamento de banco relacional. O projeto tem dependências e uma URL de conexão para usá-lo; ainda não há esquema de dados da aplicação.

### Banco relacional

Banco que organiza informações em tabelas relacionadas por identificadores. Poderia representar usuários, conversas, versões de texto e aprovações.

### SQLAlchemy — Em uso

Biblioteca Python para trabalhar com bancos de dados. No projeto é usada para criar o mecanismo de conexão e preparar sessões; modelos e consultas ainda não foram implementados.

### Driver `psycopg` — Em uso como dependência

Biblioteca que permite ao Python conversar com PostgreSQL. SQLAlchemy usa o driver para transportar comandos e resultados.

### URL de conexão — Em uso

Texto que informa ao driver como encontrar o banco e autenticar. Geralmente contém dialeto, endereço, porta, nome do banco e credenciais. Trate o valor como segredo.

### `engine` — Em uso

Componente do SQLAlchemy que administra conexões com o banco e seu pool. Não representa uma conexão única mantida aberta o tempo todo.

### Pool de conexões

Conjunto de conexões que o SQLAlchemy pode reutilizar, evitando abrir uma conexão nova para cada operação.

### `pool_pre_ping` — Em uso

Opção que verifica se uma conexão reaproveitada ainda responde antes de entregá-la. Ajuda a descartar conexões que o servidor encerrou.

### Sessão (`Session`) — Preparada

Unidade de trabalho do SQLAlchemy para executar consultas e alterações. `get_db()` cria uma sessão e a fecha ao final; nenhuma rota usa isso ainda.

### `sessionmaker` — Preparado

Fábrica que cria sessões configuradas de modo consistente. `SessionLocal` é o nome dado a essa fábrica neste projeto.

### `yield` — Em uso

Em uma função geradora, entrega um valor e pausa a execução. No padrão de dependência do FastAPI, permite fornecer a sessão à rota e continuar depois para fechá-la.

### Dependência do FastAPI

Recurso que o FastAPI prepara e injeta numa rota, como uma sessão de banco. `get_db()` está escrito para esse uso, mas ainda não foi conectado a nenhuma rota.

### Transação

Grupo de operações tratado como uma unidade: todas podem ser confirmadas juntas ou desfeitas. `autocommit=False` significa que a sessão não confirma mudanças automaticamente; o código que fizer alterações deverá controlar `commit` e `rollback`.

### `autoflush=False` — Em uso

Configuração que impede a sessão de enviar automaticamente alterações pendentes ao banco antes de algumas consultas. Isso não equivale a confirmar a transação.

### Modelo / ORM — Planejado

Classe Python que representa uma entidade armazenada em tabela, por meio do mapeamento objeto-relacional (ORM). Exemplos futuros: `Conversation` ou `PostVersion`.

### Migração de banco — Planejado

Alteração versionada do esquema do banco, como criar ou modificar tabelas. Uma ferramenta como Alembic poderá ser considerada quando houver modelos persistidos.

### SQLite

Banco relacional que armazena dados em um arquivo local. Pode ser alternativa simples para protótipos de uso individual; não é a configuração atual do projeto.

## Inteligência artificial e fluxo do agente

### Modelo de linguagem (LLM) — Planejado

Modelo de IA treinado para compreender e gerar texto. O projeto ainda não escolheu nem integrou um provedor ou modelo.

### Provedor de modelo — Planejado

Serviço ou biblioteca que dá acesso a um modelo de linguagem. A camada de integração prevista permitirá trocar o provedor sem espalhar detalhes por toda a aplicação.

### Prompt — Planejado

Instruções e contexto enviados ao modelo. Poderá combinar a solicitação do usuário, o perfil global de escrita e regras da categoria.

### Agente de IA — Planejado

Sistema que combina modelo, instruções, estado e regras para executar etapas de uma tarefa. Neste produto deverá ajudar a criar e revisar publicações, sem decidir sozinho publicá-las.

### Orquestração — Planejado

Coordenação da ordem das etapas e das decisões do agente, como analisar contexto, pedir esclarecimentos e gerar um rascunho.

### LangGraph — Planejado

Biblioteca para representar fluxos de agente como um grafo de etapas, transições e estado. Ainda não está nas dependências nem no código atual.

### Grafo

Representação de etapas conectadas por transições. Uma transição pode depender de uma condição, por exemplo: há informação suficiente para gerar o texto?

### Nó

Uma etapa executável de um grafo. Exemplos previstos são classificar o assunto, gerar conteúdo ou validar uma proposta.

### Estado do agente

Dados que acompanham uma execução: mensagens, categoria identificada, rascunho e situação de aprovação. Para retomar uma conversa depois de reiniciar o serviço, o estado necessário precisa ser persistido.

### Checkpoint — Planejado

Registro de um estado do fluxo em determinado momento. Pode permitir pausar um agente aguardando resposta ou aprovação e retomá-lo mais tarde.

### Memória da conversa

Contexto anterior relevante para uma resposta. Pode existir apenas durante uma execução ou ser recuperado de armazenamento persistente; não significa necessariamente que o modelo se lembre por conta própria.

### RAG (geração aumentada por recuperação)

Abordagem que busca informações em fontes externas e as inclui como contexto para o modelo. Não está definida como necessidade deste projeto até agora.

### Categoria de publicação — Planejado

Classificação que orienta a estrutura do texto, como projeto técnico, experiência profissional, evento ou conquista.

### Perfil global de voz — Planejado

Preferências gerais de escrita que devem permanecer consistentes entre publicações, como clareza, formalidade e tom.

### Estilo por categoria — Planejado

Orientações específicas para uma categoria. Complementam o perfil global, por exemplo, destacando aprendizados em uma publicação sobre projeto técnico.

### Multimodalidade — Planejado

Capacidade de processar mais de um tipo de entrada, como texto e imagem. O projeto prevê suporte opcional a imagens, ainda não implementado.

### Alucinação

Informação falsa ou sem suporte apresentada pelo modelo como se fosse verdadeira. O fluxo futuro deve incentivar revisão factual pelo usuário e evitar inventar resultados ou experiências.

## Conversas, versões e aprovação

### Conversa — Planejado

Sequência de mensagens sobre uma tarefa de criação. Poderá fornecer contexto para gerar e revisar uma publicação.

### Mensagem — Planejado

Uma contribuição individual da conversa, enviada pelo usuário ou produzida pelo assistente.

### Rascunho — Planejado

Texto proposto que ainda pode ser editado e não foi publicado.

### Versão de publicação — Planejado

Instantâneo identificável do texto em um momento específico. A aprovação deverá se referir à versão exata revisada.

### Aprovação humana — Planejado

Decisão explícita do usuário autorizando uma versão específica. Se o texto mudar depois, será necessária nova aprovação.

### Human-in-the-loop — Planejado

Participação humana obrigatória em uma decisão importante do fluxo. Neste produto, a publicação depende da aprovação do usuário.

### Idempotência

Propriedade segundo a qual repetir uma operação produz o mesmo efeito final, em vez de duplicá-lo. É relevante para evitar publicar duas vezes após falhas ou respostas incertas.

## Integração com LinkedIn e segurança

### Integração — Planejado

Conexão do sistema com um serviço externo por meios documentados e autorizados. A publicação no LinkedIn depende das permissões disponíveis para a aplicação.

### API oficial — Planejado

Interface fornecida e suportada pela plataforma para integração. A visão do projeto exclui automação que simule o uso da conta por métodos não oficiais.

### OAuth 2.0 — Planejado

Protocolo de autorização que permite ao usuário conceder permissões à aplicação sem entregar sua senha do LinkedIn.

### Token de acesso — Planejado

Credencial emitida durante autorização e usada para chamar operações permitidas. Deve ser armazenada e protegida com cuidado.

### Escopo / permissão — Planejado

Conjunto de ações que um token permite. A aplicação deve solicitar apenas o necessário e confirmar se a permissão para publicar está disponível.

### Rastreabilidade — Planejado

Capacidade de saber o que aconteceu e quando, como qual versão foi aprovada e qual resultado teve uma tentativa de publicação.

## Git e acompanhamento do projeto

### Git

Sistema de controle de versões que registra alterações no código e permite comparar estados ao longo do tempo.

### Repositório

Diretório do projeto acompanhado pelo Git, incluindo seu histórico de commits.

### Commit

Registro nomeado de um conjunto de alterações. O histórico do projeto mostra commits de estrutura, API, configurações e conexão com banco.

### Arquivo não rastreado

Arquivo presente localmente, mas ainda não adicionado ao controle de versão. `backend/app/infrastructure/database/session.py` estava nessa condição no momento do mapeamento.

### `.gitignore`

Arquivo que lista caminhos locais a ignorar, como `.venv` e `.env`. Ele não remove do histórico algo que já tenha sido commitado.

## Caminho de aprendizagem sugerido

1. Acompanhar o caminho de uma requisição: Uvicorn → FastAPI → rota → resposta.
2. Entender `Settings`, `.env`, variáveis de ambiente e cache.
3. Distinguir engine, sessão, conexão, transação, `commit` e `rollback`.
4. Criar um primeiro caso de uso que consulte ou grave um dado, se a persistência for necessária.
5. Só então estudar estado, nós, transições e checkpoints do LangGraph.
6. Por fim, estudar aprovação vinculada a versões e autorização OAuth para a integração externa.

Este glossário descreve o repositório conforme está hoje. Atualize as marcações de “Planejado” quando cada parte entrar no código.
