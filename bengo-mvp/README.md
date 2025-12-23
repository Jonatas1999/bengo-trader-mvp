# BenGo Trading Platform - MVP

Sistema de trading automatizado com dashboard em tempo real.

## 🚀 Instalação Rápida

### Pré-requisitos
- Python 3.8+
- Navegador moderno

### Instalação
1. Clone o repositório
2. Execute `start_system.bat`

## 📁 Estrutura do Projeto

bengo-mvp/
├── frontend/              # Dashboard web
│   ├── index.html        # Interface principal
│   └── assets/js/app.js  # Lógica JavaScript
├── backend/              # API FastAPI
│   ├── app/main.py       # Aplicação principal
│   └── requirements.txt  # Dependências
└── start_system.bat     # Inicializador automático

## 🔧 Como Usar

1. **Inicie o sistema:** Execute `start_system.bat`
2. **Acesse o dashboard:** http://localhost:8080
3. **Conecte-se:** Clique em "Conectar"
4. **Simule trades:** Clique em "Simular Trade"

## 🔌 Endpoints da API

- `GET /` - Status da API
- `GET /health` - Saúde do sistema
- `POST /api/trade` - Simular trade
- `WS /ws` - WebSocket para tempo real

## 🎯 Próximas Etapas

### Fase 2 - Sistema de Usuários
- [ ] Autenticação JWT
- [ ] Registro/login
- [ ] API Keys para desenvolvedores

### Fase 3 - Integração Real
- [ ] Integração com robô Python existente
- [ ] Conexão com corretoras (Binance/Deriv)
- [ ] Persistência em banco de dados

### Fase 4 - Dashboard Avançado
- [ ] Gráficos em tempo real
- [ ] Gerenciamento de risco
- [ ] Histórico completo de trades

## 🛠️ Tecnologias

- **Backend:** FastAPI, WebSockets, SQLAlchemy
- **Frontend:** HTML5, CSS3, JavaScript Vanilla
- **Banco de dados:** SQLite (MVP) → PostgreSQL
- **Comunicação:** REST API + WebSocket

## 📞 Suporte

Para suporte técnico ou contribuições:
1. Verifique os logs no terminal
2. Teste conexão com `http://localhost:8000/health`
3. Verifique console do navegador (F12)

## 📄 Licença

Projeto desenvolvido para fins educacionais e comerciais.

---
🔥 *Desenvolvido com paixão para traders profissionais* 🔥
