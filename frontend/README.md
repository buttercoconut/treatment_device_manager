# Treatment Device Manager Frontend

This is a lightweight Vue 3 SPA that communicates with the backend API to manage treatment parameters and monitor progress.

## Project structure

```
frontend/
├─ public/
│  └─ index.html
├─ src/
│  ├─ main.js
│  ├─ App.vue
│  ├─ router/
│  │  └─ index.js
│  ├─ store/
│  │  └─ index.js
│  ├─ services/
│  │  └─ api.js
│  ├─ components/
│  │  ├─ ParameterSetForm.vue
│  │  └─ TreatmentProgress.vue
│  └─ views/
│     ├─ Home.vue
│     ├─ ParameterSet.vue
│     └─ TreatmentProgress.vue
└─ package.json
```

## Getting started

```bash
cd frontend
npm install
npm run dev
```

The app will be available at `http://localhost:5173`.
