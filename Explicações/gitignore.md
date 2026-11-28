# `.gitignore`: o que é, por que existe e como usar

## 1. O que é o `.gitignore`?

O `.gitignore` é um arquivo de configuração do Git que informa quais
arquivos e diretórios devem ser ignorados pelo controle de versão.

Neste projeto, ele ajuda a evitar que arquivos locais, temporários,
dependências instaladas e arquivos que podem conter informações privadas
sejam adicionados acidentalmente ao repositório do GitHub.

**Importante:** `.gitignore` não é um mecanismo de segurança nem
criptografa arquivos. Ele apenas orienta o Git a não incluir
determinados arquivos que ainda não estão sendo rastreados. Se um
segredo já tiver sido commitado, adicionar seu nome ao `.gitignore` não
o remove do histórico. Nesse caso, é necessário revogar ou trocar a
credencial exposta e tratar a remoção do histórico, quando aplicável.

Nunca coloque senhas, tokens ou chaves diretamente no código-fonte ou em
arquivos que serão enviados ao GitHub.

## 2. O que foi adicionado ao `.gitignore` deste projeto?

O arquivo foi organizado por categorias para deixar claro por que cada
regra existe.

### Python

``` gitignore
__pycache__/
*.py[cod]
*.egg-info/
.pytest_cache/
.mypy_cache/
.ruff_cache/
```

-   `__pycache__/`: arquivos de cache que o Python cria ao executar
    módulos.
-   `*.py[cod]`: arquivos compilados ou otimizados do Python, como
    `.pyc`, `.pyo` e `.pyd`.
-   `*.egg-info/`: metadados gerados por ferramentas de empacotamento
    Python.
-   `.pytest_cache/`: cache criado pelo Pytest.
-   `.mypy_cache/`: cache criado pelo Mypy.
-   `.ruff_cache/`: cache criado pelo Ruff.

Esses arquivos são gerados pelas ferramentas e não precisam fazer parte
do código-fonte versionado.

### Ambientes virtuais

``` gitignore
.venv/
venv/
env/
```

Essas regras ignoram diretórios normalmente utilizados para armazenar
ambientes virtuais Python.

Neste projeto, o ambiente escolhido é `.venv/`. Ele contém uma
instalação isolada do interpretador e as bibliotecas instaladas para o
projeto. Não precisamos enviar essa pasta ao GitHub: as dependências
devem ser declaradas em arquivos próprios do projeto, para que cada
pessoa possa recriar seu ambiente.

### Variáveis de ambiente e segredos

``` gitignore
.env
.env.*
!.env.example
```

-   `.env`: arquivo normalmente utilizado para armazenar configurações
    locais, como chaves de API, senhas e URLs privadas.
-   `.env.*`: ignora variações como `.env.local` e `.env.production`.
-   `!.env.example`: exceção que permite versionar o modelo de
    configuração `.env.example`.

O `.env.example` deve conter apenas nomes de variáveis e valores
ilustrativos ou não sensíveis. Nunca copie credenciais reais para ele.

Exemplo ilustrativo:

``` env
LLM_API_KEY=
DATABASE_URL=
```

Cada pessoa deve criar seu próprio `.env` local e preencher as
configurações necessárias usando credenciais próprias.

### Editores e IDEs

``` gitignore
.idea/
.vscode/
```

Ignora configurações locais do IntelliJ IDEA e do Visual Studio Code. Se
futuramente o projeto precisar compartilhar configurações úteis do VS
Code, podemos revisar essa regra e versionar somente os arquivos
apropriados, sem incluir configurações pessoais ou segredos.

### Frontend

``` gitignore
node_modules/
dist/
build/
```

-   `node_modules/`: dependências instaladas pelo npm.
-   `dist/` e `build/`: diretórios comuns de saída de compilação ou
    build.

As dependências do frontend deverão ser recuperadas pelo gerenciador de
pacotes a partir dos arquivos de manifesto e lockfile versionados, não
copiando `node_modules` de outra máquina.

### Sistema operacional

``` gitignore
.DS_Store
Thumbs.db
```

Ignora arquivos auxiliares criados pelo macOS e pelo Windows.

### Logs

``` gitignore
*.log
```

Ignora arquivos de log. Logs locais podem conter caminhos, dados de
requisições ou outros detalhes que não devem ser publicados sem revisão.

## 3. Como uma pessoa deve preparar o projeto depois de clonar o repositório?

O `.gitignore` não instala ferramentas nem configura o projeto
automaticamente. Ele apenas evita que os caminhos listados sejam
incluídos no Git.

Quando o repositório estiver pronto para ser executado por outra pessoa,
o procedimento de preparação será documentado no `README.md`. A
sequência prevista é:

1.  Instalar as versões de ferramentas exigidas pelo projeto, conforme o
    README.
2.  Clonar o repositório e entrar na pasta do projeto.
3.  Criar um ambiente virtual Python local.
4.  Ativar o ambiente virtual.
5.  Instalar as dependências declaradas pelo projeto, usando o arquivo
    de dependências oficial que estiver configurado (por exemplo,
    `pyproject.toml` ou `requirements.txt`).
6.  Criar o `.env` local a partir do `.env.example`, quando esse modelo
    estiver disponível, e preencher os valores necessários com
    credenciais próprias.
7.  Executar os testes e os comandos de inicialização documentados no
    README.

Exemplo de clonagem:

``` bash
git clone <URL_DO_REPOSITORIO>
cd <PASTA_DO_PROJETO>
```

Exemplo de criação do ambiente virtual com Python 3.13:

``` bash
py -3.13 -m venv .venv
```

No PowerShell:

``` powershell
.\.venv\Scripts\Activate.ps1
```

No Git Bash:

``` bash
source .venv/Scripts/activate
```

A instalação das dependências e os comandos de execução só devem ser
executados conforme os arquivos e instruções efetivamente presentes no
repositório. Não se deve presumir que `requirements.txt`, scripts ou
serviços já existem antes de serem criados.

## 4. Como conferir se uma regra está funcionando?

Para verificar se o Git está ignorando um caminho, use:

``` bash
git check-ignore -v .venv/
```

O parâmetro `-v` mostra qual regra do `.gitignore` fez o Git ignorar o
caminho.

Para consultar o estado do repositório:

``` bash
git status
```

Um arquivo ignorado normalmente não aparece como arquivo não rastreado
(`untracked`).

Se um arquivo já estiver sendo rastreado pelo Git, adicioná-lo ao
`.gitignore` não interrompe automaticamente o rastreamento. É necessário
removê-lo do índice, preservando o arquivo local:

``` bash
git rm --cached caminho/do/arquivo
```

Antes de executar esse comando, confirme que o arquivo não deve
permanecer versionado e que há uma cópia local segura.

## 5. Cuidados antes de enviar alterações ao GitHub

Antes de executar `git add` e `git commit`, revise:

``` bash
git status
```

Confira os arquivos que serão incluídos e examine as alterações:

``` bash
git diff
```

Depois de preparar os arquivos com `git add`, confira também:

``` bash
git diff --cached
```

Verifique se não há `.env`, tokens, senhas, chaves privadas, arquivos
pessoais ou dados de usuários entre os arquivos preparados.

Se uma credencial real for publicada, considere-a comprometida:
revogue-a ou gere outra imediatamente. Apagar o arquivo em um commit
posterior não garante que o segredo desapareça do histórico ou de cópias
já feitas.

## 6. Resumo

O `.gitignore` mantém o repositório mais limpo e reduz o risco de
publicar arquivos locais ou sensíveis por acidente. Ele não substitui
revisão antes do commit, gerenciamento seguro de credenciais nem
documentação de instalação.

As regras podem evoluir conforme o projeto incorporar novas ferramentas.
Sempre que uma nova tecnologia gerar arquivos locais, temporários ou
sensíveis, devemos avaliar se eles precisam ser adicionados ao
`.gitignore`.
