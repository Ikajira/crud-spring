# 📊 DataDash Analytics

Uma aplicação robusta de análise de dados em tempo real com interface web intuitiva. DataDash Analytics permite visualizar, monitorar e analisar dados de forma eficiente através de um dashboard moderno e responsivo.

## ✨ Características

- 📈 Dashboard interativo com visualizações de dados em tempo real
- 🎨 Interface web moderna e responsiva
- 🐳 Suporte para deployment com Docker e Docker Compose
- 🔧 Configuração flexível e modular
- 📊 Análise de dados avançada
- 💾 Armazenamento e gerenciamento de dados

## 🚀 Início Rápido

### Pré-requisitos

- Python 3.8+
- Docker e Docker Compose (opcional, mas recomendado)
- pip (gerenciador de pacotes Python)

### Instalação Local

1. Clone o repositório:
```bash
git clone https://github.com/Ikajira/datadash-analytics.git
cd datadash-analytics
```

2. Crie um ambiente virtual (recomendado):
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Execute a aplicação:
```bash
python -m src.main
```

A aplicação estará disponível em `http://localhost:5000`

### Instalação com Docker

1. Construa e inicie os contêineres:
```bash
docker-compose up --build
```

2. Acesse a aplicação em `http://localhost:5000`

3. Para parar os contêineres:
```bash
docker-compose down
```

## 📁 Estrutura do Projeto

```
datadash-analytics/
├── config/                 # Arquivos de configuração
├── src/                    # Código-fonte principal
│   ├── main.py            # Ponto de entrada da aplicação
│   └── ...
├── static/
│   └── css/               # Estilos CSS
├── Docker                 # Configuração Docker
├── docker-compose.yml     # Orquestração de contêineres
├── requirements.txt       # Dependências de produção
├── requirementsdev.txt    # Dependências de desenvolvimento
├── LICENSE                # Licença MIT
└── README.md             # Este arquivo
```

## 📦 Dependências

### Produção
As dependências de produção estão listadas em `requirements.txt` e incluem:
- Framework web para a aplicação
- Bibliotecas de análise de dados
- Ferramentas de visualização

### Desenvolvimento
As dependências adicionais de desenvolvimento estão em `requirementsdev.txt` e incluem:
- Ferramentas de teste
- Linters e formatadores
- Bibliotecas de debugging

## 🔧 Configuração

As configurações da aplicação estão localizadas na pasta `config/`. Você pode ajustar parâmetros como:
- Porta da aplicação
- Conexões de banco de dados
- Níveis de log
- Variáveis de ambiente específicas

## 💻 Desenvolvimento

Para desenvolvimento local com dependências estendidas:

```bash
pip install -r requirements.txt -r requirementsdev.txt
```

## 🐳 Docker

O projeto inclui suporte completo para Docker:

- **Dockerfile**: Define a imagem Docker da aplicação
- **docker-compose.yml**: Orquestra múltiplos contêineres (aplicação, banco de dados, etc.)

Comandos úteis:

```bash
# Construir imagens
docker-compose build

# Iniciar em background
docker-compose up -d

# Ver logs
docker-compose logs -f

# Executar comandos no contêiner
docker-compose exec <service> <command>

# Parar tudo
docker-compose down
```

## 📊 Uso

Após iniciar a aplicação, acesse o dashboard através do navegador. A interface permite:

- Visualizar métricas em tempo real
- Analisar tendências de dados
- Exportar relatórios
- Configurar alertas personalizados

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👤 Autor

**Kaique Souza** - [@Ikajira](https://github.com/Ikajira)

## 🙏 Agradecimentos

Agradecimentos especiais a todos os contribuidores e à comunidade de código aberto que tornam projetos como este possíveis.

## 📞 Suporte

Se encontrar problemas ou tiver dúvidas:

1. Verifique as [issues existentes](https://github.com/Ikajira/datadash-analytics/issues)
2. Crie uma nova issue com detalhes do problema
3. Consulte a documentação na pasta `config/`

---

**Desenvolvido por Kaique Souza**
