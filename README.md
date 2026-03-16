# SQLDocker

O **SQLDocker** é um projeto voltado à criação de um ambiente estruturado e reprodutível para execução de bancos de dados SQL utilizando contêineres Docker. A proposta do repositório é demonstrar, de forma prática e organizada, como tecnologias de **containerização** podem ser empregadas para facilitar a configuração, a distribuição e a replicação de ambientes de banco de dados em diferentes sistemas computacionais.

A utilização de contêineres permite isolar completamente o ambiente do banco de dados, garantindo maior consistência entre ambientes de desenvolvimento, testes e experimentação. Dessa forma, o projeto contribui para boas práticas de engenharia de software e infraestrutura, especialmente em cenários que demandam portabilidade, padronização e facilidade de implantação.

## Objetivos do Projeto

O projeto possui como principais objetivos:

* Demonstrar a utilização do **Docker** para execução de bancos de dados SQL em contêineres.
* Estruturar um ambiente reproduzível para desenvolvimento e experimentação com SQL.
* Facilitar a implantação de um banco de dados sem a necessidade de instalação direta no sistema operacional.
* Servir como base para estudos, testes e integração com aplicações que utilizem bancos de dados relacionais.

Além disso, o projeto pode ser utilizado como ponto de partida para ambientes mais complexos envolvendo **microserviços**, **integração contínua** e **infraestruturas baseadas em contêineres**.

## Tecnologias Utilizadas

As principais tecnologias empregadas neste projeto incluem:

* **Docker** – plataforma de containerização para execução de aplicações em ambientes isolados.
* **Docker Compose** – ferramenta para definição e gerenciamento de múltiplos contêineres.
* **SQL** – linguagem padrão para manipulação e consulta de dados em bancos de dados relacionais.

## Estrutura do Repositório

```
sqldocker/
│
├── docker-compose.yml
├── Dockerfile
├── init.sql
└── README.md
```

### Descrição dos Arquivos

* **docker-compose.yml**
  Define a configuração e a orquestração dos serviços que compõem o ambiente do banco de dados.

* **Dockerfile**
  Responsável pela construção da imagem Docker utilizada pelo projeto.

* **init.sql**
  Contém scripts SQL utilizados para inicialização ou configuração inicial do banco de dados.

* **README.md**
  Documento de descrição, utilização e organização do projeto.

## Pré-requisitos

Para executar o projeto, é necessário possuir instaladas as seguintes ferramentas:

* Docker
* Docker Compose

Verifique a instalação com os comandos:

```bash
docker --version
docker-compose --version
```

## Execução do Projeto

1. Clone o repositório

```bash
git clone https://github.com/vitor-souza-ime/sqldocker.git
```

2. Acesse o diretório do projeto

```bash
cd sqldocker
```

3. Inicie o ambiente utilizando Docker Compose

```bash
docker-compose up -d
```

4. Verifique os contêineres em execução

```bash
docker ps
```

## Acesso ao Banco de Dados

Após a inicialização do ambiente, o banco de dados poderá ser acessado através das configurações definidas no arquivo `docker-compose.yml`.

Ferramentas que podem ser utilizadas para conexão incluem:

* DBeaver
* MySQL Workbench
* Clientes SQL via terminal
* Aplicações que utilizem drivers de conexão SQL

## Aplicações e Possíveis Extensões

O ambiente criado neste projeto pode ser utilizado em diferentes contextos, tais como:

* desenvolvimento de aplicações que dependem de bancos de dados relacionais
* experimentação e testes com consultas SQL
* integração com aplicações backend
* criação de ambientes de teste isolados
* suporte a projetos de ensino e pesquisa em banco de dados

Entre possíveis evoluções do projeto estão:

* persistência de dados utilizando volumes Docker
* automação de migrações de banco de dados
* integração com pipelines de integração contínua
* integração com aplicações desenvolvidas em diferentes linguagens de programação

## Autor

**Vitor Souza**

## Licença

Este projeto está disponibilizado para fins acadêmicos, educacionais e de experimentação tecnológica.
