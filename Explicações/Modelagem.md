# LinkedIn AI Agent — Modelagem conceitual do banco de dados

**Status:** proposta consolidada para orientar a primeira implementação dos modelos SQLAlchemy  
**Banco de dados:** PostgreSQL  
**ORM:** SQLAlchemy 2.x  
**Objetivo deste documento:** registrar as entidades, suas responsabilidades, os relacionamentos e as decisões de modelagem antes da criação das migrations.

---

## 1. Visão geral

O banco de dados deverá armazenar os dados necessários para que o usuário possa:

- conectar sua conta do LinkedIn por meio da autorização oficial;
- iniciar e acompanhar publicações;
- preservar as diferentes versões de um texto;
- aprovar ou rejeitar uma versão específica;
- anexar uma ou mais imagens a cada versão;
- registrar as tentativas de publicação e seus resultados;
- recuperar seu histórico posteriormente.

A modelagem separa informações que possuem responsabilidades e ciclos de vida diferentes. O texto de uma publicação, por exemplo, pertence a uma versão; a tentativa de enviar essa versão ao LinkedIn é outro registro.

## 2. Entidades propostas

A estrutura inicial será composta por:

1. `User`
2. `LinkedInConnection`
3. `Post`
4. `PostVersion`
5. `Approval`
6. `MediaAsset`
7. `PostVersionMedia`
8. `Publication`

### 2.1. User — usuário da aplicação

Representa a pessoa que utiliza a aplicação e é proprietária dos dados armazenados.

**Campos propostos:**

| Campo | Tipo conceitual | Finalidade |
|---|---|---|
| `id` | UUID | Identificador único do usuário. |
| `name` | String | Nome da pessoa. |
| `username` | String | Nome de usuário único, caso seja utilizado na interface ou no acesso. |
| `email` | String | E-mail único do usuário. |
| `password_hash` | String | Hash da senha, caso a aplicação utilize autenticação própria por e-mail e senha. |
| `created_at` | DateTime | Data de criação do registro. |
| `updated_at` | DateTime | Data da última atualização. |

**Decisões e observações:**

- `User` identifica o proprietário dos dados; não representa a conta do LinkedIn.
- O contexto necessário para escrever uma publicação pode ser informado na conversa. Isso não elimina a necessidade de identificar a quem pertencem as conversas, publicações, imagens e conexões persistidas.
- O login da aplicação e a autorização do LinkedIn são mecanismos diferentes.
- Se for confirmado que haverá login próprio com e-mail e senha, armazenaremos somente `password_hash`, nunca a senha em texto puro.
- Não será criado um campo de “tipo de texto favorito”. As orientações de escrita poderão ser tratadas por um perfil global de voz e por estilos específicos de publicação, em uma etapa própria.
- `username` pode ser opcional se não houver uma funcionalidade que realmente o utilize. `email` e `username`, quando preenchidos, devem ter restrições de unicidade.

### 2.2. LinkedInConnection — conexão autorizada com o LinkedIn

Representa a autorização concedida pelo usuário para que a aplicação acesse os recursos permitidos pelo LinkedIn.

**Campos propostos:**

| Campo | Tipo conceitual | Finalidade |
|---|---|---|
| `id` | UUID | Identificador da conexão. |
| `user_id` | UUID / FK | Usuário proprietário da conexão. |
| `linkedin_member_id` | String | Identificador do membro no LinkedIn, quando disponibilizado. |
| `access_token_encrypted` | String ou tipo apropriado | Token de acesso protegido por criptografia. |
| `refresh_token_encrypted` | String, opcional | Token de renovação, quando disponibilizado pelo fluxo autorizado. |
| `expires_at` | DateTime, opcional | Data e hora de expiração do token de acesso. |
| `scopes` | Campo apropriado | Permissões concedidas, conforme os dados retornados pelo fluxo de autorização. |
| `created_at` | DateTime | Data de criação da conexão. |
| `updated_at` | DateTime | Data da última atualização. |

**Decisões e observações:**

- Não é a API que expira: normalmente, são os tokens que possuem prazo de validade.
- A aplicação não deverá solicitar nem armazenar a senha do LinkedIn.
- Tokens são segredos: não devem ser registrados em logs nem expostos em respostas da API.
- A disponibilidade de refresh token, os prazos e as permissões dependem do produto e do fluxo de autorização efetivamente disponibilizados pelo LinkedIn.
- A política inicial pode permitir uma conexão ativa por usuário. Se houver necessidade de múltiplas contas, a cardinalidade poderá ser ampliada.

### 2.3. Post — publicação como unidade de trabalho

Representa a publicação como um todo, independentemente de quantas versões de texto sejam produzidas.

**Campos propostos:**

| Campo | Tipo conceitual | Finalidade |
|---|---|---|
| `id` | UUID | Identificador da publicação. |
| `user_id` | UUID / FK | Usuário proprietário da publicação. |
| `title` | String, opcional | Título interno para facilitar a identificação na aplicação. |
| `current_version_id` | UUID / FK, opcional | Referência à versão atual da publicação, se essa conveniência for adotada. |
| `created_at` | DateTime | Data de criação. |
| `updated_at` | DateTime | Data da última atualização. |

**Decisões e observações:**

- O texto não será armazenado diretamente em `Post`. O conteúdo pertence a `PostVersion`.
- `title` é um título interno e opcional; não significa que a publicação do LinkedIn precise ter um título separado.
- `Post` não terá um `media_asset_id`, pois uma versão pode utilizar várias imagens.
- Para evitar duplicidade de informação, o estado editorial da versão fica em `PostVersion`. O resultado de envio fica em `Publication`. Não é necessário manter em `Post` uma cópia desses mesmos estados.
- `current_version_id` é opcional. Se for usado, deverá apontar para uma versão pertencente ao próprio `Post`; essa integridade pode exigir uma constraint ou validação adicional.

### 2.4. PostVersion — versões do conteúdo

Armazena cada versão relevante do texto de uma publicação.

**Campos propostos:**

| Campo | Tipo conceitual | Finalidade |
|---|---|---|
| `id` | UUID | Identificador da versão. |
| `post_id` | UUID / FK | Publicação à qual a versão pertence. |
| `version_number` | Integer | Número sequencial da versão dentro da publicação. |
| `content` | Text | Conteúdo textual daquela versão. |
| `status` | Enum ou String validada | Situação editorial da versão. |
| `created_at` | DateTime | Data de criação da versão. |
| `created_by` | Identificador ou referência apropriada, opcional | Origem da alteração, caso seja necessário distinguir usuário e agente. |

**Estados editoriais propostos:**

| Estado | Significado |
|---|---|
| `draft` | Versão em elaboração. |
| `pending_approval` | Versão aguardando decisão do usuário. |
| `approved` | Versão aprovada pelo usuário. |
| `rejected` | Versão rejeitada pelo usuário. |

**Decisões e observações:**

- Cada alteração que deva ser preservada gera uma nova versão; não sobrescrevemos o conteúdo de uma versão anterior.
- Uma aprovação deve estar vinculada à versão exata, não apenas à publicação.
- `published` não será um estado editorial de `PostVersion`. Uma versão pode estar aprovada e uma tentativa de envio ainda falhar. O envio efetivo será registrado em `Publication`.
- `version_number` deverá ser único dentro de cada publicação, por meio de uma constraint única composta por (`post_id`, `version_number`).
- Versões rejeitadas serão preservadas. Não haverá exclusão automática após sete dias, pois isso comprometeria o histórico e a possibilidade de recuperação.
- A política de exclusão de dados poderá ser definida posteriormente, considerando solicitações do usuário e requisitos legais.

### 2.5. Approval — decisão de aprovação ou rejeição

Registra a decisão humana sobre uma versão específica.

**Campos propostos:**

| Campo | Tipo conceitual | Finalidade |
|---|---|---|
| `id` | UUID | Identificador da decisão. |
| `post_version_id` | UUID / FK | Versão avaliada. |
| `user_id` | UUID / FK | Usuário que tomou a decisão. |
| `decision` | Enum ou String validada | `approved` ou `rejected`. |
| `comment` | Text, opcional | Observação ou justificativa fornecida pelo usuário. |
| `decided_at` | DateTime | Data e hora da decisão. |

**Por que existe uma entidade separada?**

O estado atual em `PostVersion` informa a situação editorial da versão. `Approval` preserva o registro da decisão: quem decidiu, quando decidiu e qual foi a decisão.

Isso oferece rastreabilidade. Também permite manter um histórico de decisões caso uma versão volte a ser submetida à avaliação, desde que essa possibilidade seja prevista nas regras de negócio.

A aprovação deve ser invalidada para fins de publicação quando o conteúdo mudar. Como cada alteração gera uma nova versão, a decisão anterior permanece ligada somente à versão antiga.

### 2.6. MediaAsset — arquivo de mídia

Representa um arquivo armazenado e seus metadados. Não é necessário guardar o conteúdo binário da imagem diretamente no PostgreSQL.

**Campos propostos:**

| Campo | Tipo conceitual | Finalidade |
|---|---|---|
| `id` | UUID | Identificador do arquivo. |
| `user_id` | UUID / FK | Usuário proprietário do arquivo. |
| `storage_key` | String | Chave ou caminho do objeto no serviço de armazenamento. |
| `original_filename` | String | Nome original do arquivo enviado. |
| `content_type` | String | Tipo MIME, por exemplo `image/jpeg`. |
| `size_bytes` | Integer | Tamanho do arquivo em bytes. |
| `created_at` | DateTime | Data de armazenamento. |

**Decisões e observações:**

- O arquivo será armazenado em Object Storage; o PostgreSQL manterá os metadados e a referência ao arquivo.
- A chave de armazenamento não deve ser confundida com uma URL pública permanente. O acesso poderá ocorrer por mecanismo controlado, como URL temporária assinada.
- `user_id` permite organizar uma biblioteca pessoal de mídia e verificar a propriedade do arquivo.
- A proposta permite reutilizar uma imagem em diferentes versões e publicações.
- O serviço de Object Storage ainda deverá ser escolhido. A implementação local poderá utilizar uma solução compatível com o fluxo planejado, sem acoplar as regras de negócio a um fornecedor específico.

### 2.7. PostVersionMedia — associação entre versões e imagens

Relaciona as versões das publicações aos arquivos de mídia utilizados em cada uma delas.

**Campos propostos:**

| Campo | Tipo conceitual | Finalidade |
|---|---|---|
| `id` | UUID | Identificador da associação. |
| `post_version_id` | UUID / FK | Versão que utiliza a imagem. |
| `media_asset_id` | UUID / FK | Arquivo associado. |
| `position` | Integer | Ordem de apresentação da imagem. |

**Decisões e observações:**

- Uma versão pode ter várias imagens.
- Um mesmo arquivo pode ser reutilizado em diferentes versões.
- Portanto, o relacionamento entre `PostVersion` e `MediaAsset` é muitos-para-muitos, materializado por `PostVersionMedia`.
- `position` preserva a ordem das imagens.
- Recomenda-se uma constraint única em (`post_version_id`, `position`) para impedir duas imagens na mesma posição de uma versão.
- Também pode ser adotada uma constraint única em (`post_version_id`, `media_asset_id`) para impedir que o mesmo arquivo seja associado duas vezes à mesma versão.
- A camada de aplicação deverá verificar se o `MediaAsset` pertence ao mesmo usuário proprietário da publicação.

### 2.8. Publication — tentativa de publicação no LinkedIn

Registra cada operação de envio de uma versão aprovada ao LinkedIn.

**Campos propostos:**

| Campo | Tipo conceitual | Finalidade |
|---|---|---|
| `id` | UUID | Identificador da tentativa. |
| `post_version_id` | UUID / FK | Versão que será ou foi enviada. |
| `linkedin_connection_id` | UUID / FK | Conexão utilizada na operação. |
| `status` | Enum ou String validada | Estado da tentativa. |
| `linkedin_post_id` | String, opcional | Identificador retornado pelo LinkedIn em caso de sucesso. |
| `attempted_at` | DateTime, opcional | Data e hora em que a tentativa foi iniciada. |
| `completed_at` | DateTime, opcional | Data e hora em que a operação terminou. |
| `error_code` | String, opcional | Código de erro retornado ou classificado. |
| `error_message` | Text, opcional | Descrição segura do erro, sem tokens ou segredos. |
| `idempotency_key` | String, opcional | Chave para ajudar a impedir operações duplicadas, se suportada pelo fluxo de integração. |
| `created_at` | DateTime | Data de criação do registro. |

**Estados operacionais possíveis:**

| Estado | Significado |
|---|---|
| `pending` | Operação registrada, ainda não iniciada. |
| `in_progress` | Envio em andamento. |
| `succeeded` | LinkedIn confirmou o sucesso. |
| `failed` | A operação falhou de forma conhecida. |
| `unknown` | O resultado não pôde ser confirmado; exige reconciliação antes de tentar novamente. |

**Decisões e observações:**

- A publicação só poderá ser iniciada após aprovação explícita da versão exata.
- Uma versão aprovada pode ter uma tentativa de publicação com falha.
- Uma nova tentativa deverá gerar um novo registro em `Publication`, preservando a tentativa anterior.
- Falhas com resultado incerto não devem provocar repetição automática sem verificação, para reduzir o risco de publicações duplicadas.
- O registro deve permitir identificar qual versão foi enviada e qual conexão foi utilizada.

---

## 3. Relacionamentos e cardinalidades

| Origem | Destino | Cardinalidade | Explicação |
|---|---|---|---|
| `User` | `LinkedInConnection` | 1:N, conforme política adotada | Um usuário pode possuir uma ou mais conexões autorizadas. |
| `User` | `Post` | 1:N | Um usuário pode criar várias publicações. |
| `User` | `MediaAsset` | 1:N | Um usuário pode armazenar vários arquivos. |
| `Post` | `PostVersion` | 1:N | Uma publicação pode possuir várias versões. |
| `PostVersion` | `Approval` | 1:N ao longo do histórico | Uma versão pode ter registros de decisão conforme as regras de reavaliação. |
| `PostVersion` | `MediaAsset` | N:N | Uma versão pode usar várias imagens, e uma imagem pode ser reutilizada. |
| `PostVersion` | `Publication` | 1:N | Uma versão pode ter várias tentativas de envio. |
| `LinkedInConnection` | `Publication` | 1:N | Uma conexão pode ser utilizada em várias operações de publicação. |

### Representação simplificada

```text
User
 ├── LinkedInConnection
 ├── Post
 │    └── PostVersion
 │         ├── Approval
 │         ├── PostVersionMedia ─── MediaAsset
 │         └── Publication ─────── LinkedInConnection
 └── MediaAsset
```

A representação é simplificada. `PostVersionMedia` é a tabela de associação entre `PostVersion` e `MediaAsset`; `Publication` registra operações que utilizam uma conexão autorizada.

## 4. Fluxo dos dados

Um exemplo do ciclo de vida de uma publicação:

1. O usuário cria uma publicação (`Post`).
2. O agente produz o primeiro conteúdo, registrado como `PostVersion` número 1.
3. O usuário rejeita a primeira versão. A decisão é registrada em `Approval`, e a versão permanece preservada com estado `rejected`.
4. O agente ou o usuário produz uma nova versão, número 2.
5. O usuário associa imagens à versão por meio de `PostVersionMedia`.
6. O usuário aprova a versão 2. A decisão é registrada em `Approval`, e a versão passa a `approved`.
7. A aplicação cria um registro em `Publication` e tenta enviar a versão aprovada usando uma `LinkedInConnection` válida.
8. O resultado da operação é registrado em `Publication`.

Se o envio falhar, a aprovação continua válida para aquela versão, mas a operação não é considerada publicada. Uma nova tentativa deve ser registrada separadamente.

## 5. Regras de integridade importantes

Além dos tipos de dados, a modelagem deverá aplicar regras de integridade:

- IDs devem ser chaves primárias, preferencialmente UUID.
- Chaves estrangeiras devem impedir referências a registros inexistentes.
- E-mail e username, quando utilizados, devem respeitar a unicidade.
- `version_number` deve ser único dentro de cada `Post`.
- Uma versão não pode receber uma aprovação de um usuário diferente do proprietário da publicação.
- Uma imagem associada a uma versão deve pertencer ao mesmo usuário da publicação.
- A ordem (`position`) das imagens deve ser única dentro de uma versão.
- Somente versões aprovadas podem iniciar uma operação de publicação.
- A publicação deve registrar a versão exata e a conexão utilizadas.
- Tokens e outros segredos nunca devem aparecer em logs ou respostas públicas da API.

Algumas regras envolvem mais de uma tabela e deverão ser garantidas pela camada de aplicação ou por constraints apropriadas no banco, conforme a possibilidade técnica.

## 6. Decisões ainda pendentes

A modelagem está suficientemente definida para orientar a primeira implementação, mas algumas decisões precisam ser confirmadas antes ou durante as etapas correspondentes:

1. **Autenticação da aplicação:** confirmar se haverá login próprio com e-mail e senha. Se sim, implementar `password_hash`; se outro mecanismo for escolhido, ajustar os campos de autenticação.
2. **Conexões LinkedIn:** definir se o usuário poderá conectar uma única conta ou várias.
3. **Object Storage:** escolher o serviço de armazenamento de imagens e a estratégia de acesso aos arquivos.
4. **Exclusão e retenção:** definir como atender solicitações de exclusão de conta, publicações, versões e arquivos.
5. **Reavaliação de versões:** definir se uma versão rejeitada poderá voltar a ser submetida à aprovação ou se cada revisão sempre criará uma nova versão.
6. **Integração LinkedIn:** confirmar os escopos, os prazos de tokens e os mecanismos de publicação disponíveis para a aplicação.

Esses pontos não impedem a compreensão do modelo conceitual, mas devem ser resolvidos antes de implementar as partes que dependem deles.

## 7. Escopo da primeira implementação

Não é necessário implementar todas as entidades de uma só vez.

Uma sequência coerente é:

1. Preparar a classe-base declarativa e a descoberta de metadados pelo Alembic.
2. Implementar `User`.
3. Implementar `LinkedInConnection` quando a integração OAuth for iniciada.
4. Implementar `Post` e `PostVersion`.
5. Implementar `Approval`.
6. Implementar `MediaAsset` e `PostVersionMedia` junto da estratégia real de armazenamento.
7. Implementar `Publication` quando o fluxo de publicação estiver sendo desenvolvido.

As migrations deverão ser geradas a partir de modelos reais e revisadas antes de serem aplicadas ao PostgreSQL. Não será criada uma migration vazia apenas para avançar o histórico.

---

**Conclusão:** a modelagem separa a identidade do usuário, a autorização do LinkedIn, a publicação, suas versões, as decisões humanas, os arquivos de mídia e as operações de envio. Essa separação preserva o histórico, evita misturar aprovação com publicação efetiva e permite evoluir o sistema sem concentrar responsabilidades em uma única tabela.
