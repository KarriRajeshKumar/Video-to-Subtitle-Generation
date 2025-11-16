# 🚀 Deployment Guide - Vercel

This guide covers deploying the Cerevyn Video-to-Subtitle application to Vercel.

## 📋 Overview

- **Frontend**: Next.js → Deploy to Vercel ✅
- **Backend**: FastAPI → Deploy separately (Railway, Render, or Fly.io recommended)

## 🎯 Option 1: Frontend on Vercel + Backend on Railway/Render (Recommended)

### Step 1: Deploy Backend (Railway/Render)

#### Railway Deployment

1. **Sign up** at [railway.app](https://railway.app)
2. **Create New Project** → Deploy from GitHub
3. **Select your repository** and choose the `backend` folder
4. **Configure Environment Variables**:
   ```
   PORT=8000
   CORS_ORIGINS=https://your-vercel-app.vercel.app
   ```
5. **Add Build Command**: (Railway auto-detects Python)
   - No build command needed for Python
6. **Add Start Command**:
   ```
   uvicorn main:app --host 0.0.0.0 --port $PORT
   ```
7. **Deploy** - Railway will automatically deploy
8. **Copy the backend URL** (e.g., `https://your-app.railway.app`)

#### Render Deployment

1. **Sign up** at [render.com](https://render.com)
2. **New** → **Web Service**
3. **Connect your GitHub repository**
4. **Configure**:
   - **Name**: `cerevyn-backend`
   - **Root Directory**: `backend`
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. **Environment Variables**:
   ```
   PORT=8000
   CORS_ORIGINS=https://your-vercel-app.vercel.app
   ```
6. **Deploy** and copy the backend URL

### Step 2: Deploy Frontend to Vercel

1. **Install Vercel CLI** (if not installed):
   ```bash
   npm i -g vercel
   ```

2. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

3. **Login to Vercel**:
   ```bash
   vercel login
   ```

4. **Deploy**:
   ```bash
   vercel
   ```
   - Follow the prompts
   - Select your project settings

5. **Set Environment Variables** in Vercel Dashboard:
   - Go to your project → Settings → Environment Variables
   - Add:
     ```
     NEXT_PUBLIC_API_URL=https://your-backend-url.railway.app
     ```

6. **Redeploy** to apply environment variables:
   ```bash
   vercel --prod
   ```

### Step 3: Update CORS in Backend

Update your backend CORS settings to include your Vercel domain:

```python
# In backend/main.py, update CORS middleware:
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "https://your-app.vercel.app",  # Add your Vercel URL
        "https://*.vercel.app",  # Or allow all Vercel preview deployments
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 🎯 Option 2: Full Stack on Vercel (Serverless Functions)

This approach converts the FastAPI backend to Vercel serverless functions.

### Step 1: Create Vercel Configuration

Create `vercel.json` in the project root (already created below).

### Step 2: Convert Backend to Serverless Functions

The backend needs to be restructured as serverless functions. This is more complex but possible.

### Step 3: Deploy

```bash
vercel
```

---

## 📁 Required Files for Vercel Deployment

### 1. `vercel.json` (Project Root)

```json
{
  "version": 2,
  "builds": [
    {
      "src": "frontend/package.json",
      "use": "@vercel/next"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "frontend/$1"
    }
  ],
  "env": {
    "NEXT_PUBLIC_API_URL": "@next_public_api_url"
  }
}
```

### 2. `.vercelignore` (Project Root)

```
backend/
static/
*.pyc
__pycache__/
venv/
.env
.env.local
```

### 3. Update `frontend/.env.production` (Optional)

```env
NEXT_PUBLIC_API_URL=https://your-backend-url.railway.app
```

---

## 🔧 Environment Variables Setup

### Vercel Dashboard

1. Go to your project on [vercel.com](https://vercel.com)
2. Navigate to **Settings** → **Environment Variables**
3. Add the following:

| Variable | Value | Environment |
|----------|-------|-------------|
| `NEXT_PUBLIC_API_URL` | `https://your-backend.railway.app` | Production, Preview, Development |

### Backend (Railway/Render)

| Variable | Value |
|----------|-------|
| `PORT` | `8000` (or auto-assigned) |
| `CORS_ORIGINS` | `https://your-app.vercel.app` |

---

## 🚀 Quick Deploy Commands

### Frontend (Vercel)

```bash
cd frontend
vercel --prod
```

### Backend (Railway)

- Automatic on git push (if connected to GitHub)

### Backend (Render)

- Automatic on git push (if connected to GitHub)

---

## 📝 Post-Deployment Checklist

- [ ] Backend deployed and accessible
- [ ] Frontend deployed on Vercel
- [ ] Environment variables set in Vercel
- [ ] CORS configured in backend
- [ ] Test video upload
- [ ] Test transcription
- [ ] Test subtitle download
- [ ] Check logs for errors

---

## 🐛 Troubleshooting

### CORS Errors

- Ensure backend CORS includes your Vercel domain
- Check environment variable `CORS_ORIGINS`

### API Connection Issues

- Verify `NEXT_PUBLIC_API_URL` is set correctly
- Check backend is running and accessible
- Test backend health endpoint: `https://your-backend.railway.app/health`

### Build Failures

- Check Node.js version (Vercel uses 18.x by default)
- Verify all dependencies in `package.json`
- Check build logs in Vercel dashboard

### File Upload Issues

- Check backend file size limits
- Verify static directories exist
- Check backend logs for errors

---

## 🔒 Security Considerations

1. **Rate Limiting**: Add rate limiting to backend
2. **File Size Limits**: Set maximum upload size
3. **Authentication**: Add auth if needed
4. **HTTPS**: Vercel provides HTTPS automatically
5. **Environment Variables**: Never commit secrets

---

## 📊 Monitoring

### Vercel Analytics

- Enable in Vercel dashboard
- Monitor performance and errors

### Backend Logs

- **Railway**: View logs in dashboard
- **Render**: View logs in dashboard

---

## 🔄 Continuous Deployment

Both Vercel and Railway/Render support automatic deployments:

- **Vercel**: Auto-deploys on push to main branch
- **Railway**: Auto-deploys on push to main branch
- **Render**: Auto-deploys on push to main branch

---

## 💡 Alternative Backend Hosting Options

If Railway/Render don't work for you:

1. **Fly.io**: Great for Python apps
2. **Heroku**: Traditional option (paid)
3. **AWS Lambda**: Serverless (requires refactoring)
4. **Google Cloud Run**: Container-based
5. **DigitalOcean App Platform**: Simple deployment

---

## 📞 Support

For deployment issues:
- Check Vercel documentation: https://vercel.com/docs
- Check Railway docs: https://docs.railway.app
- Check Render docs: https://render.com/docs

