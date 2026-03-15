# Put This Project on GitHub & Add a Link to Your CV

So recruiters can open your link and see that you built it: **push the code to GitHub** and optionally **deploy a live demo**.

---

## Step 1: Push the project to GitHub

### 1.1 Create a new repository on GitHub

1. Go to [github.com](https://github.com) and sign in.
2. Click **“+”** (top right) → **“New repository”**.
3. **Repository name:** e.g. `telecom-churn-prediction`
4. **Description:** e.g. `Full-stack ML platform: churn prediction + retention recommendations (FastAPI, React, XGBoost)`
5. Choose **Public**.
6. **Do not** add a README, .gitignore, or license (you already have them).
7. Click **“Create repository”**.

### 1.2 Push your code from your PC

Open **PowerShell** (or Terminal) in your project folder and run:

```powershell
cd c:\Users\PMY\Desktop\internship

# Initialize git (if not already)
git init

# Add everything
git add .

# First commit
git commit -m "Telecom Churn Prediction Platform - FastAPI, React, XGBoost"

# Add your GitHub repo as remote (replace YOUR_USERNAME and REPO_NAME with yours)
git remote add origin https://github.com/YOUR_USERNAME/telecom-churn-prediction.git

# Push (main branch)
git branch -M main
git push -u origin main
```

Use your real GitHub username and repo name. If GitHub asks for login, use a **Personal Access Token** (Settings → Developer settings → Personal access tokens) as the password.

**You now have a GitHub link**, e.g.:  
`https://github.com/YOUR_USERNAME/telecom-churn-prediction`

You can put this link on your CV. People who open it will see the code, README, and structure.

---

## Step 2: Add a live demo link (optional but strong for CV)

So the link on your CV opens the **working app** (dashboard in the browser), not only the code.

You need two things:

1. **Backend** running somewhere (API).
2. **Frontend** running somewhere, pointing to that API.

### Option A: Free and simple (good for CV)

**Frontend:** Vercel (free, easy)  
**Backend:** Render free tier (or Railway)

#### Deploy backend (e.g. Render)

1. Go to [render.com](https://render.com), sign up.
2. **New** → **Web Service**.
3. Connect your GitHub repo.
4. **Root directory:** leave empty or set to `backend` if Render supports it; otherwise you may need a repo that contains only the backend, or use a **Docker** deploy and point to `backend/Dockerfile`.
5. **Build:** `pip install -r backend/requirements.txt` (if root is repo root) or `pip install -r requirements.txt` (if root is `backend`).
6. **Start:** `uvicorn main:app --host 0.0.0.0 --port $PORT` (run from `backend` folder).
7. **Important:** Upload or bake in the model:
   - Either run `python backend/train.py` in a **one-off** job (with data in the repo) and save the model (e.g. to a volume or artifact),  
   - Or **commit** the trained `backend/models/` (churn_model.joblib, preprocessor.joblib, metrics.json) so the server can load them at start.
8. Deploy. Copy the backend URL, e.g. `https://your-app.onrender.com`.

#### Deploy frontend (Vercel)

1. Go to [vercel.com](https://vercel.com), sign up with GitHub.
2. **Add New** → **Project** → import the same GitHub repo.
3. **Root Directory:** `frontend`.
4. **Build Command:** `npm run build`.
5. **Environment variable:**  
   `VITE_API_URL` = your backend URL, e.g. `https://your-app.onrender.com`
6. Deploy. Copy the frontend URL, e.g. `https://telecom-churn-xxx.vercel.app`.

**Live demo link for CV:** the Vercel URL (e.g. `https://telecom-churn-xxx.vercel.app`).

### Option B: Only GitHub link (no live server)

If you don’t deploy:

- Put the **GitHub repo link** on your CV.
- In the repo **README**, add a line at the top, e.g.  
  **“Live demo: [link]”** (when you have it) or **“Clone the repo and run with Docker: `docker-compose up --build`”**.

Recruiters can open the repo, read the README, and see the project structure and that you built it.

---

## What to put on your CV

- **Project name:** Telecom Churn Prediction Platform (or similar).
- **Link:**  
  - **Live demo:** `https://your-vercel-app.vercel.app`  
  - **Code:** `https://github.com/YOUR_USERNAME/telecom-churn-prediction`
- **One line:** e.g. “Full-stack ML platform: customer churn prediction (FastAPI, React, XGBoost) with retention recommendations and Docker deployment.”

---

## Quick checklist

| Step | Done |
|------|------|
| Create GitHub repo | ☐ |
| `git init`, `add`, `commit`, `remote`, `push` | ☐ |
| Add repo link to CV | ☐ |
| (Optional) Deploy backend (e.g. Render) | ☐ |
| (Optional) Deploy frontend (e.g. Vercel) with `VITE_API_URL` | ☐ |
| Add live demo link to README and CV | ☐ |

Once the code is on GitHub, your CV link shows you’ve done the project. A live demo link makes it even clearer.
