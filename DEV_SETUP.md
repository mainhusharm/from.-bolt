TraderEdgePro - Local Development Setup

Prerequisites
- Python 3.10+
- Node.js 18+ and npm
- Unix tools: lsof

Quick start (one command)
1) Copy sample env files
   - cp .env.sample .env
   - cp customer-service/.env.sample customer-service/.env
   - cp trade_mentor_service/.env.sample trade_mentor_service/.env
   - cp signal_generator/.env.sample signal_generator/.env
   - cp lot_size_calculator/.env.sample lot_size_calculator/.env

2) Start everything
   - python3 run.py

What run.py does
- Installs Node deps (root + services)
- Installs Python deps for Flask services
- Builds the SPA with Vite (dist/)
- Creates ./instance/dev.db and seeds default users
- Starts the following services:
  - Journal API (Flask)       http://127.0.0.1:5000
  - Forex Data Service        http://127.0.0.1:5009
  - Lot Size Calculator       http://127.0.0.1:3002
  - SMC Signal Generator      http://127.0.0.1:5005
  - Customer Support Hub      http://127.0.0.1:5007
  - Trade Mentor (WebSocket)  http://127.0.0.1:5008
  - Frontend (Vite dev)       http://127.0.0.1:5175

Default users (seeded)
- Admin: admin@example.com / admin123 (premium)
- Test:  test@example.com  / password123 (premium)

Health checks
- Journal API:           GET http://127.0.0.1:5000/health
- Forex Data Service:    GET http://127.0.0.1:5009/health
- Lot Size Calculator:   GET http://127.0.0.1:3002/health
- Signal Generator:      GET http://127.0.0.1:5005/health
- Customer Service:      GET http://127.0.0.1:5007/health
- Trade Mentor:          GET http://127.0.0.1:5008/health

Environment variables
- Root .env controls Flask and common settings (see .env.sample)
- Each Node service has its own .env (see *.env.sample in each service directory)
- By default, external integrations are disabled in local:
  - DISABLE_EMAILS=true (no real emails)
  - GEMINI_API_KEY is empty (AI mentor returns a stubbed message)
  - CS_DB_CONNECTION empty (customer-service skips MongoDB connection)

Troubleshooting
- Ports in use: run.py attempts to free common dev ports via lsof
- Database resets: run.py recreates instance/dev.db each run
- CORS: Journal API allows http://localhost:5175 by default
- yfinance: Forex service proxies data via yfinance; if rate-limited, retry later

Scripts
- npm start -> python3 run.py
- npm run dev -> Vite dev server only

