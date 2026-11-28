# Ambiente virtual Python (`venv`)

## 1. O que é um ambiente virtual?

Um ambiente virtual Python é um espaço isolado para executar um projeto
e instalar as bibliotecas das quais ele depende.

Neste projeto, utilizaremos o módulo `venv`, que já faz parte da
biblioteca padrão do Python. O ambiente foi criado na pasta `.venv/`, na
raiz do repositório.

O objetivo é impedir que as dependências do LinkedIn AI Agent se
misturem com bibliotecas de outros projetos ou com a instalação global
do Python.

## 2. Por que vamos utilizar?

O LinkedIn AI Agent terá várias dependências, como FastAPI, LangGraph,
Pydantic, SQLAlchemy e bibliotecas para integração com provedores
externos.

Essas bibliotecas possuem versões próprias e podem depender de outras
bibliotecas. Projetos diferentes podem precisar de versões diferentes de
um mesmo pacote.

Sem isolamento, instalar ou atualizar uma dependência para um projeto
pode afetar outro. Com um ambiente virtual por projeto:

-   cada projeto mantém suas próprias dependências;
-   podemos testar atualizações sem alterar os outros projetos;
-   fica mais fácil reproduzir o ambiente em outra máquina;
-   reduzimos conflitos entre versões;
-   o Python global permanece separado das bibliotecas específicas da
    aplicação.

O ambiente virtual não substitui o controle de dependências. As
bibliotecas e suas versões deverão ser declaradas em um arquivo de
configuração do projeto, como `pyproject.toml` ou `requirements.txt`.

## 3. Onde será utilizado no LinkedIn AI Agent?

O ambiente virtual ficará na raiz do projeto:

``` text
Linkedin IA agent/
├── .venv/
├── backend/
├── frontend/
├── .gitignore
└── README.md
```

A pasta `.venv/` é local e está no `.gitignore`, portanto não será
enviada ao GitHub.

O ambiente será utilizado principalmente para:

-   executar o backend Python com FastAPI;
-   executar o fluxo do agente com LangGraph;
-   instalar e utilizar bibliotecas Python;
-   executar testes com Pytest;
-   executar ferramentas de qualidade e análise estática que forem
    adotadas.

O frontend React/TypeScript terá seu próprio ecossistema de
dependências, gerenciado pelo Node.js e npm. O `venv` não gerencia
pacotes JavaScript.

## 4. Como criamos o ambiente virtual?

Neste projeto escolhemos Python 3.13. O ambiente foi criado com:

``` powershell
py -3.13 -m venv .venv
```

Entendendo o comando:

-   `py`: Python Launcher do Windows, que permite selecionar uma
    instalação Python.
-   `-3.13`: seleciona a versão 3.13.
-   `-m`: executa um módulo Python como programa.
-   `venv`: módulo padrão que cria ambientes virtuais.
-   `.venv`: diretório de destino do ambiente.

A escolha explícita da versão ajuda a evitar que o ambiente seja criado
acidentalmente com outra instalação Python disponível no computador.

## 5. Como ativar e desativar?

A ativação ajusta o terminal atual para priorizar os executáveis e as
bibliotecas do ambiente virtual.

### Windows PowerShell

``` powershell
.\.venv\Scripts\Activate.ps1
```

Quando ativado, o terminal normalmente mostra `(.venv)` no início da
linha.

No ambiente utilizado neste projeto, o PowerShell bloqueou inicialmente
a execução do script por causa da política de execução. A ativação foi
possível com uma exceção limitada ao processo atual:

``` powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Essa alteração vale somente para a sessão atual do PowerShell e deixa de
valer quando ela é encerrada. Não é necessário alterar permanentemente a
política do sistema para seguir o procedimento deste projeto.

### Git Bash

``` bash
source .venv/Scripts/activate
```

### Desativar

Em qualquer um desses terminais, use:

``` bash
deactivate
```

A desativação retorna o terminal ao contexto Python anterior. Ela não
apaga o ambiente virtual.

## 6. Como confirmar que estamos usando o ambiente correto?

Com o ambiente ativado, execute:

``` powershell
python --version
python -m pip --version
```

O caminho exibido pelo `pip` deve estar dentro da pasta `.venv`.

Também podemos verificar o executável Python:

``` powershell
python -c "import sys; print(sys.executable)"
```

O resultado deve apontar para um caminho semelhante a:

``` text
...\Linkedin IA agent\.venv\Scripts\python.exe
```

Se o caminho apontar para uma instalação global, confira se o ambiente
virtual foi ativado no terminal correto.

## 7. Como outra pessoa recria o ambiente ao clonar o GitHub?

A pasta `.venv/` não é compartilhada no repositório. Cada pessoa cria
seu próprio ambiente na máquina local.

Depois de clonar o projeto e entrar na pasta, a pessoa deverá:

1.  Instalar a versão Python exigida pelo projeto.
2.  Criar o ambiente virtual.
3.  Ativá-lo no terminal utilizado.
4.  Instalar as dependências declaradas no repositório.
5.  Criar as configurações locais necessárias, seguindo o `.env.example`
    e o README.

Criação no Windows com Python 3.13:

``` powershell
py -3.13 -m venv .venv
```

Ativação no PowerShell:

``` powershell
.\.venv\Scripts\Activate.ps1
```

Ativação no Git Bash:

``` bash
source .venv/Scripts/activate
```

A instalação de dependências dependerá do padrão adotado pelo projeto.
Por exemplo, se houver um `requirements.txt`:

``` powershell
python -m pip install -r requirements.txt
```

Se o projeto utilizar `pyproject.toml`, o comando dependerá da
ferramenta e da configuração escolhidas. A instrução definitiva deverá
estar no README.

## 8. Quais alternativas existem se não utilizássemos `venv`?

`venv` é a opção escolhida para este projeto, mas não é a única maneira
de gerenciar ambientes Python.

### 8.1. Instalação global

Seria possível instalar bibliotecas diretamente na instalação principal
do Python.

**Vantagem:** menos etapas iniciais.

**Desvantagens:** - projetos diferentes compartilham as mesmas
bibliotecas; - versões exigidas por projetos podem entrar em conflito; -
atualizações podem afetar aplicações que já funcionavam; - fica mais
difícil reproduzir o ambiente de desenvolvimento.

Para um projeto com várias dependências, não é a abordagem recomendada.

### 8.2. Um usuário ou instalação Python separado

Também é possível manter instalações Python diferentes ou utilizar
instalações específicas por usuário.

Isso ajuda a separar versões do interpretador, mas não oferece, por si
só, isolamento completo das dependências de cada projeto. Dois projetos
que usam a mesma instalação ainda podem disputar versões de pacotes.

### 8.3. Conda

Conda permite criar ambientes isolados e gerenciar pacotes Python e
dependências não Python.

**Vantagens:** - útil em ciência de dados, computação científica e
dependências nativas; - permite gerenciar ambientes e versões; - pode
instalar dependências que não são distribuídas apenas pelo pip.

**Desvantagens:** - adiciona outra ferramenta ao fluxo; - pode ser
desnecessário para uma aplicação web Python convencional; - exige que a
equipe padronize seu uso.

### 8.4. uv

`uv` é uma ferramenta moderna para gerenciamento de projetos,
dependências e ambientes Python. Pode criar e gerenciar ambientes
virtuais, além de oferecer instalação rápida de pacotes.

**Vantagens:** - desempenho; - gerenciamento integrado de dependências e
ambientes; - possibilidade de padronizar o projeto com lockfile.

**Desvantagens:** - a equipe precisa conhecer e adotar mais uma
ferramenta; - precisamos definir o fluxo e a configuração antes de
utilizá-la.

Podemos avaliar `uv` futuramente, mas não precisamos introduzi-lo agora.

### 8.5. Docker

Docker pode executar a aplicação dentro de um contêiner com uma imagem
Python e suas dependências.

**Vantagens:** - ambiente mais próximo entre desenvolvimento, testes e
produção; - isolamento em nível de contêiner; - facilita reproduzir
serviços e dependências de sistema.

**Desvantagens:** - exige instalação e configuração do Docker; -
adiciona conceitos de imagens, contêineres, volumes e redes; - não
elimina a necessidade de declarar e gerenciar as dependências Python.

Docker e `venv` não são necessariamente alternativas excludentes. É
possível utilizar um ambiente virtual durante o desenvolvimento local e
também empacotar a aplicação em um contêiner. Também é possível criar
imagens em que as dependências são instaladas diretamente no ambiente
isolado do próprio contêiner.

## 9. Decisão adotada

Para o início do LinkedIn AI Agent, adotamos:

-   Python 3.13;
-   `venv`, módulo nativo do Python;
-   diretório `.venv/` na raiz do projeto;
-   dependências instaladas dentro desse ambiente;
-   `.venv/` ignorada pelo Git;
-   dependências declaradas e documentadas no repositório para permitir
    a reconstrução do ambiente.

Essa escolha é simples, suficiente para o desenvolvimento inicial e não
impede uma futura adoção de `uv` ou Docker, caso exista uma
justificativa técnica.

## 10. Resumo

O ambiente virtual é a área isolada na qual executaremos o backend
Python e instalaremos suas dependências. Ele não é enviado ao GitHub:
cada pessoa recria seu próprio ambiente a partir da versão de Python e
das dependências documentadas no projeto.

A finalidade é obter isolamento, reduzir conflitos e tornar o
desenvolvimento mais previsível e reproduzível.
