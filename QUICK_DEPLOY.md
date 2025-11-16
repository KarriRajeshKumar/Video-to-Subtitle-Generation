# ⚡ Quick Vercel Deployment Guide

## 🚀 Fastest Way to Deploy

### Prerequisites
- GitHub account
- Vercel account (free): https://vercel.com/signup
- Railway account (free): https://railway.app/signup

---

## Step 1: Deploy Backend (5 minutes)

### Option A: Railway (Recommended)

1. Go to [railway.app](https://railway.app) and sign up
2. Click **"New Project"** → **"Deploy from GitHub repo"**
3. Select your repository
4. Railway will auto-detect Python
5. Set **Root Directory** to: `backend`
6. Add environment variable:
   - Key: `CORS_ORIGINS`
   - Value: `http://localhost:3000` (update after frontend deploy)
7. Click **Deploy**
8. **Copy your backend URL** (e.g., `https://your-app.railway.app`)

### Option B: Render

1. Go to [render.com](https://render.com) and sign up
2. Click **"New"** → **"Web Service"**
3. Connect your GitHub repository
4. Configure:
   - **Name**: `cerevyn-backend`
   - **Root Directory**: `backend`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add environment variable:
   - Key: `CORS_ORIGINS`
   - Value: `http://localhost:3000`
6. Click **"Create Web Service"**
7. **Copy your backend URL**

---

## Step 2: Deploy Frontend to Vercel (3 minutes)

### Method 1: Vercel Dashboard (Easiest)

1. Go to [vercel.com](https://vercel.com) and sign up/login
2. Click **"Add New"** → **"Project"**
3. Import your GitHub repository
4. Configure:
   - **Framework Preset**: Next.js (auto-detected)
   - **Root Directory**: `frontend`
   - **Build Command**: (leave default)
   - **Output Directory**: (leave default)
5. Add Environment Variable:
   - Key: `NEXT_PUBLIC_API_URL`
   - Value: `https://your-backend.railway.app` (from Step 1)
6. Click **"Deploy"**
7. Wait for deployment (2-3 minutes)
8. **Copy your Vercel URL** (e.g., `https://your-app.vercel.app`)

### Method 2: Vercel CLI

```bash
# Install Vercel CLI
npm i -g vercel

# Navigate to frontend
cd frontend

# Login
vercel login

# Deploy
vercel

# Set environment variable
vercel env add NEXT_PUBLIC_API_URL
# Enter: https://your-backend.railway.app

# Deploy to production
vercel --prod
```

---

## Step 3: Update Backend CORS (1 minute)

1. Go back to Railway/Render dashboard
2. Update environment variable `CORS_ORIGINS`:
   ```
   http://localhost:3000,https://your-app.vercel.app
   ```
3. Redeploy backend (or it will auto-redeploy)

---

## Step 4: Test Your Deployment

1. Visit your Vercel URL: `https://your-app.vercel.app`
2. Upload a test video
3. Select language (e.g., Telugu or Hindi)
4. Wait for transcription
5. Download subtitles

---

## ✅ Done!

Your app is now live:
- **Frontend**: `https://your-app.vercel.app`
- **Backend**: `https://your-backend.railway.app`

---

## 🔧 Troubleshooting

### CORS Error?
- Check `CORS_ORIGINS` includes your Vercel URL
- Format: `http://localhost:3000,https://your-app.vercel.app`

### API Not Working?
- Check `NEXT_PUBLIC_API_URL` in Vercel environment variables
- Test backend: `https://your-backend.railway.app/health`

### Build Failed?
- Check Vercel build logs
- Ensure `frontend/package.json` exists
- Verify Node.js version (18+)

---

## 📝 Environment Variables Summary

### Vercel (Frontend)
```
NEXT_PUBLIC_API_URL=https://your-backend.railway.app
```

### Railway/Render (Backend)
```
CORS_ORIGINS=http://localhost:3000,https://your-app.vercel.app
PORT=8000 (auto-set)
```

---

## 🎉 Next Steps

- Custom domain: Add in Vercel settings
- Analytics: Enable in Vercel dashboard
- Monitoring: Check Railway/Render logs
- Updates: Auto-deploys on git push!

