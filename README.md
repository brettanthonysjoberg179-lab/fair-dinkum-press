# 🐎 Gallops Tipper

A lightweight, high-performance Node.js & Express REST API serving Australian gallops racing tips, trackwork notes, and confidence ratings.

## Prerequisites

- Node.js `>=20.6.0`

## Getting Started

1. Install dependencies:
   ```bash
   npm install
   ```

2. Start the development server:
   ```bash
   npm start
   ```

## API Endpoints

- `GET /` - Interactive dashboard & API overview
- `GET /api/tips` - Retrieve structured racing tips from `data/tips.json`
- `GET /api/health` - Health check & server uptime metrics

## Testing

Run the automated test suite:
```bash
node --test tests/app.test.js
```
# agentforge
