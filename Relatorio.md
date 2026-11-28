# LinkedIn AI Agent

## Relatório de visão, funcionamento e decisões do projeto

**Status:** documento de referência inicial\
**Finalidade:** registrar as decisões de produto, funcionamento e
arquitetura estabelecidas para o projeto.\
**Público:** documento destinado à divulgação pública.

------------------------------------------------------------------------

## 1. Visão geral

O **LinkedIn AI Agent** será uma aplicação web pessoal que auxilia na
criação, revisão e publicação de conteúdos para o LinkedIn.

A aplicação permitirá que o usuário descreva uma experiência, projeto,
evento, conquista ou outro assunto por meio de uma conversa em linguagem
natural. Com base nesse contexto e nas preferências de escrita
configuradas, o agente produzirá uma sugestão de publicação em inglês,
adequada a um público profissional internacional.

O objetivo não é automatizar indiscriminadamente a presença do usuário
na rede social. A aplicação deverá funcionar como um assistente de
produção de conteúdo, mantendo o usuário responsável pelas decisões
editoriais e pela autorização de publicação.

## 2. Objetivos do produto

-   Transformar informações fornecidas pelo usuário em publicações
    profissionais para o LinkedIn.
-   Manter consistência com uma identidade de escrita global, sem
    eliminar as particularidades de cada tipo de publicação.
-   Permitir criação e refinamento de conteúdo por meio de conversa.
-   Aceitar imagens como material complementar, quando disponíveis.
-   Permitir revisão e aprovação humana antes de qualquer publicação.
-   Registrar versões e resultados das operações para oferecer
    rastreabilidade.

## 3. Princípios de funcionamento

### 3.1. Autonomia assistida

O agente terá autonomia para analisar o contexto, identificar
necessidades de informação, sugerir uma abordagem, gerar textos e propor
revisões.

**A publicação, entretanto, dependerá sempre de aprovação explícita do
usuário.**

O agente não deverá publicar por iniciativa própria, interpretar
silêncio como autorização ou contornar a etapa de aprovação.

### 3.2. Interação conversacional

A experiência principal será baseada em conversa, e não em um formulário
extenso como ponto de partida.

O usuário poderá explicar livremente o que deseja publicar. Quando as
informações forem insuficientes ou ambíguas, o agente deverá fazer
perguntas objetivas antes de produzir uma versão final.

A interface será uma aplicação web.

### 3.3. Idiomas

-   **Idioma inicial da interface:** português.
-   **Idioma padrão das publicações geradas:** inglês.

A geração em inglês busca atender a um público profissional global. A
escolha do idioma da interface não determina o idioma do conteúdo
publicado.

### 3.4. Imagens opcionais

O usuário poderá fornecer imagens para contextualizar ou complementar
uma publicação.

A ausência de imagem não deverá impedir a criação de conteúdo textual.
Quando houver imagens, o agente poderá considerá-las na interpretação do
contexto e na elaboração da sugestão, respeitando os limites técnicos e
de segurança da implementação.

## 4. Identidade de escrita

A geração de conteúdo combinará dois níveis de orientação:

1.  **Perfil global de voz:** define características relativamente
    constantes da comunicação do usuário, como tom, nível de
    formalidade, clareza, estilo de argumentação e preferências gerais.
2.  **Estilos por categoria:** permitem adaptar a escrita ao objetivo e
    ao contexto de cada publicação.

O perfil global deverá manter a consistência da comunicação. Os estilos
específicos poderão ajustar a estrutura, a ênfase e o tom sem
descaracterizar essa identidade.

## 5. Categorias iniciais de publicação

As categorias iniciais propostas para organizar a geração são:

-   **Experiência profissional (Professional Experience):** atividades,
    aprendizados, responsabilidades e experiências de trabalho.
-   **Projeto técnico (Technical Project):** desenvolvimento de
    projetos, soluções, tecnologias, desafios e resultados técnicos.
-   **Eventos e networking (Events & Networking):** participação em
    eventos, encontros profissionais, palestras e conexões.
-   **Conquistas (Achievements):** resultados, reconhecimentos,
    certificações e marcos relevantes.

Essas categorias constituem o escopo inicial e poderão ser ampliadas
conforme a evolução do produto.

## 6. Fluxo esperado de criação e publicação

O fluxo funcional previsto é:

1.  **Entrada de contexto:** o usuário inicia uma conversa e descreve o
    assunto da publicação. Pode anexar imagens, se desejar.
2.  **Análise:** o agente interpreta a mensagem, identifica o objetivo e
    verifica se há informações suficientes.
3.  **Esclarecimento:** se necessário, o agente faz perguntas para
    preencher lacunas importantes.
4.  **Classificação:** o agente identifica a categoria mais adequada ou
    solicita confirmação quando houver ambiguidade.
5.  **Preparação das instruções:** o sistema combina o perfil global de
    voz com as orientações da categoria.
6.  **Geração:** o agente produz uma proposta de publicação em inglês.
7.  **Revisão:** o conteúdo é apresentado ao usuário, que pode solicitar
    alterações por conversa.
8.  **Aprovação:** antes da publicação, o usuário deve aprovar
    explicitamente a versão que será publicada.
9.  **Publicação:** após a aprovação, o sistema verifica a autorização
    necessária e realiza a operação por meio da integração oficial
    disponível.
10. **Registro do resultado:** a aplicação registra o resultado da
    tentativa, incluindo sucesso ou falha.

A aprovação deve estar vinculada à versão exata do texto. Se o conteúdo
for alterado depois da aprovação, a aprovação anterior deixa de valer e
a nova versão precisa ser aprovada.

## 7. Histórico, versões e rastreabilidade

A aplicação deverá preservar informações suficientes para acompanhar a
evolução de uma publicação.

Conceitualmente, serão considerados:

-   conversas e mensagens;
-   publicações geradas;
-   versões de uma publicação;
-   arquivos de mídia associados;
-   decisões de aprovação;
-   tentativas e resultados de publicação.

Esse histórico permitirá identificar qual conteúdo foi aprovado e qual
versão foi efetivamente enviada.

Falhas ou respostas incertas durante a publicação deverão ser tratadas
com cautela. O sistema não deverá repetir automaticamente uma operação
sem avaliar o risco de criar publicações duplicadas.

## 8. Integração com o LinkedIn

A publicação será implementada por meio dos mecanismos oficiais de
integração do LinkedIn, condicionada à disponibilidade de acesso,
permissões e aprovação exigidas pela plataforma.

A aplicação deverá utilizar o fluxo de autorização apropriado, como
OAuth 2.0, e solicitar somente as permissões necessárias à
funcionalidade implementada.

O escopo de permissão para publicação em nome do membro, quando
disponível e aprovado para a aplicação, deverá ser confirmado durante a
etapa de integração. Não se presume que a aplicação terá acesso
irrestrito ao perfil, ao histórico ou a todos os recursos do LinkedIn.

A aplicação não deverá solicitar nem armazenar a senha do LinkedIn do
usuário, nem recorrer a mecanismos não oficiais de automação para
simular o acesso à conta.

## 9. Arquitetura técnica proposta

A solução será desenvolvida inicialmente como um **monólito modular**.
Essa abordagem mantém a implantação e a operação mais simples do que uma
arquitetura de microsserviços, sem impedir a separação clara das
responsabilidades internas.

### 9.1. Tecnologias previstas

  -----------------------------------------------------------------------
  Área                    Tecnologia proposta     Responsabilidade
  ----------------------- ----------------------- -----------------------
  Backend                 Python + FastAPI        API, autenticação,
                                                  regras de aplicação e
                                                  coordenação dos
                                                  serviços

  Frontend                React + TypeScript      Interface web e
                                                  experiência
                                                  conversacional

  Orquestração do agente  LangGraph               Fluxo de etapas,
                                                  decisões e interações
                                                  do agente

  Validação e schemas     Pydantic                Estrutura e validação
                                                  dos dados

  Persistência            PostgreSQL              Armazenamento dos dados
                                                  da aplicação

  ORM                     SQLAlchemy              Mapeamento entre
                                                  objetos Python e banco
                                                  de dados

  Testes                  Pytest                  Testes automatizados
  -----------------------------------------------------------------------

As tecnologias representam a direção arquitetural escolhida para o
projeto. Versões e dependências específicas serão definidas e
registradas durante a implementação.

### 9.2. Responsabilidades separadas

O **FastAPI** será responsável pela camada de aplicação:
disponibilização dos endpoints, validação das entradas, autenticação,
autorização, regras de negócio e comunicação com os serviços.

O **LangGraph** será responsável pela orquestração do fluxo do agente:
quais etapas executar, quais decisões tomar, quando solicitar
esclarecimentos, quando gerar ou revisar conteúdo e quando aguardar uma
decisão humana.

O LangGraph não substituirá o backend nem será responsável sozinho por
toda a persistência, segurança ou lógica de negócio.

### 9.3. Organização conceitual do código

A estrutura inicial poderá seguir esta organização:

``` text
linkedin-ai-agent/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   ├── api/
│   │   ├── domain/
│   │   ├── application/
│   │   ├── infrastructure/
│   │   └── agent/
│   ├── tests/
│   ├── alembic/
│   └── pyproject.toml
├── frontend/
│   └── src/
├── docker-compose.yml
├── .env.example
└── README.md
```

A estrutura é uma referência inicial, sujeita a ajustes justificados
durante a implementação.

-   `core`: configurações e componentes fundamentais da aplicação.
-   `api`: rotas, dependências e camada HTTP.
-   `domain`: conceitos e regras centrais do domínio.
-   `application`: serviços e casos de uso.
-   `infrastructure`: integrações externas, banco de dados, provedor de
    modelos e armazenamento.
-   `agent`: estado, grafo, nós, ferramentas e instruções do agente.
-   `tests`: testes automatizados.

## 10. Fluxo conceitual do agente

O fluxo de orquestração poderá conter etapas equivalentes a:

-   analisar a entrada;
-   classificar a publicação;
-   recuperar as instruções de escrita;
-   considerar as imagens fornecidas;
-   gerar o conteúdo;
-   validar a proposta;
-   apresentar o resultado;
-   aguardar aprovação humana;
-   publicar somente após autorização;
-   registrar o resultado.

A execução deverá ser compatível com pausas entre interações. A
aprovação pode ocorrer minutos ou horas depois da geração; portanto, o
sistema deverá persistir o estado necessário para retomar o fluxo sem
depender de uma requisição HTTP permanentemente aberta ou de um processo
em memória.

## 11. Modelo conceitual de dados

As entidades iniciais consideradas para orientar o desenho do banco são:

-   **User:** usuário da aplicação.
-   **VoiceProfile:** perfil global de voz e escrita.
-   **WritingStyle:** instruções específicas por categoria.
-   **Conversation:** contexto de uma interação.
-   **Message:** mensagens trocadas na conversa.
-   **Post:** publicação em elaboração ou publicada.
-   **PostVersion:** versão específica do conteúdo.
-   **MediaAsset:** imagem ou outro arquivo associado.
-   **Approval:** decisão humana vinculada a uma versão.
-   **LinkedInConnection:** conexão autorizada com o LinkedIn.
-   **Publication:** registro da operação e do resultado da publicação.

Esse modelo é conceitual. A estrutura final será refinada conforme os
casos de uso e as necessidades de persistência forem implementados.

## 12. Segurança e limites de autonomia

A implementação deverá observar, desde o início:

-   segredos e credenciais mantidos fora do código-fonte;
-   configuração por variáveis de ambiente;
-   validação dos dados recebidos;
-   autenticação e autorização nas operações protegidas;
-   armazenamento seguro dos tokens de integração;
-   solicitação de permissões mínimas necessárias;
-   aprovação humana obrigatória antes de publicar;
-   registro das decisões e dos resultados relevantes;
-   tratamento cuidadoso de falhas para reduzir o risco de duplicidade.

Este documento não contém credenciais, tokens, senhas, identificadores
de conta ou quaisquer outros dados sigilosos.

## 13. Estratégia de desenvolvimento

O projeto será construído em etapas incrementais, validando cada parte
antes de avançar.

1.  Preparar o ambiente de desenvolvimento.
2.  Criar a estrutura inicial do backend e documentar as decisões.
3.  Configurar persistência e modelo inicial de dados.
4.  Integrar um provedor de modelos de linguagem por meio de uma camada
    desacoplada.
5.  Implementar o fluxo do agente com LangGraph.
6.  Persistir conversas e checkpoints para permitir retomada.
7.  Implementar o perfil global de voz e os estilos por categoria.
8.  Adicionar suporte a imagens.
9.  Implementar aprovação humana e controle de versões.
10. Desenvolver a interface web.
11. Implementar e validar a integração oficial com o LinkedIn.
12. Ampliar testes, observabilidade e preparação para implantação.

A ordem poderá ser ajustada quando uma dependência técnica exigir,
preservando os princípios e requisitos funcionais definidos.

## 14. Qualidade e critérios de engenharia

O desenvolvimento deverá priorizar clareza, manutenção e compreensão do
código, em vez de adicionar ferramentas ou camadas sem necessidade.

Entre as práticas previstas estão:

-   responsabilidades bem delimitadas;
-   dependências justificadas e registradas;
-   configuração separada do código;
-   testes automatizados para regras e fluxos importantes;
-   documentação atualizada;
-   controle de versão;
-   logs estruturados e tratamento explícito de erros;
-   versionamento das instruções utilizadas pelo agente;
-   avaliação da qualidade das respostas geradas;
-   separação entre lógica de negócio e detalhes de provedores externos.

A arquitetura poderá evoluir conforme o produto demonstrar necessidades
reais, evitando complexidade prematura.

## 15. Decisões consolidadas e pontos ainda sujeitos a validação

### Decisões consolidadas

-   O produto será uma aplicação web pessoal.
-   A função central será auxiliar na criação e publicação de conteúdo
    para o LinkedIn.
-   A interação principal será conversacional.
-   A interface inicial será em português e as publicações serão geradas
    em inglês.
-   A escrita combinará um perfil global com estilos por categoria.
-   Imagens serão opcionais.
-   O agente trabalhará em modo assistido, com aprovação humana
    obrigatória antes da publicação.
-   O projeto adotará inicialmente uma arquitetura de monólito modular.
-   A direção tecnológica será Python, FastAPI, React, TypeScript,
    LangGraph, Pydantic, SQLAlchemy, PostgreSQL e Pytest.

### Pontos que exigem validação durante a implementação

-   Provedor e modelo de linguagem a utilizar.
-   Versões exatas das bibliotecas e ferramentas.
-   Disponibilidade e aprovação das permissões necessárias na API do
    LinkedIn.
-   Detalhes finais do modelo de dados e das políticas de retenção.
-   Solução de armazenamento de imagens para além do ambiente local de
    desenvolvimento.
-   Estratégia de implantação e infraestrutura de produção.

------------------------------------------------------------------------

**Este relatório registra a visão e as decisões iniciais do LinkedIn AI
Agent.** Ele serve como referência para orientar a implementação e
poderá ser atualizado quando decisões forem revisadas ou novos
requisitos forem definidos.
