# 📦 Vercel Deployment - Complete Setup

## 🎯 What You Need

1. **Frontend**: Next.js app → Deploy to Vercel
2. **Backend**: FastAPI app → Deploy to Railway or Render
3. **Files Created**: All configuration files are ready!

---

## 📁 Files Created for Deployment

### Root Directory
- ✅ `vercel.json` - Vercel configuration
- ✅ `.vercelignore` - Files to exclude from Vercel
- ✅ `DEPLOYMENT.md` - Detailed deployment guide
- ✅ `QUICK_DEPLOY.md` - Quick start guide

### Backend Directory
- ✅ `railway.json` - Railway configuration
- ✅ `render.yaml` - Render configuration
- ✅ `Procfile` - Heroku/Render process file
- ✅ `runtime.txt` - Python version specification
- ✅ `main.py` - Updated with CORS environment variable support

---

## 🚀 Quick Start (5 Steps)

### 1. Deploy Backend to Railway
```
1. Go to railway.app → New Project → GitHub
2. Select repo → Set root: "backend"
3. Add env: CORS_ORIGINS=http://localhost:3000
4. Deploy → Copy URL
```

### 2. Deploy Frontend to Vercel
```
1. Go to vercel.com → Add Project → GitHub
2. Set root: "frontend"
3. Add env: NEXT_PUBLIC_API_URL=<railway-url>
4. Deploy → Copy URL
```

### 3. Update Backend CORS
```
Update CORS_ORIGINS in Railway:
http://localhost:3000,https://your-app.vercel.app
```

### 4. Test
```
Visit Vercel URL → Upload video → Test!
```

### 5. Done! 🎉

---

## 🔑 Environment Variables

### Vercel (Frontend)
```env
NEXT_PUBLIC_API_URL=https://your-backend.railway.app
```

### Railway/Render (Backend)
```env
CORS_ORIGINS=http://localhost:3000,https://your-app.vercel.app
PORT=8000 (auto)
```

---

## 📋 Deployment Checklist

- [ ] Backend deployed on Railway/Render
- [ ] Backend URL copied
- [ ] Frontend deployed on Vercel
- [ ] Environment variables set
- [ ] CORS updated with Vercel URL
- [ ] Test video upload works
- [ ] Test transcription works
- [ ] Test subtitle download works

---

## 🆘 Common Issues

### Issue: CORS Error
**Solution**: Update `CORS_ORIGINS` in backend to include Vercel URL

### Issue: API Not Found
**Solution**: Check `NEXT_PUBLIC_API_URL` in Vercel environment variables

### Issue: Build Failed
**Solution**: Check build logs, ensure Node.js 18+ and all dependencies installed

---

## 📚 Documentation Files

- **QUICK_DEPLOY.md** - Fastest way to deploy (start here!)
- **DEPLOYMENT.md** - Detailed step-by-step guide
- **README.md** - Project documentation

---

## 🔄 Auto-Deployment

Both platforms support auto-deploy:
- **Vercel**: Deploys on push to `main` branch
- **Railway**: Deploys on push to `main` branch
- **Render**: Deploys on push to `main` branch

---

## 💡 Pro Tips

1. **Use Railway** for backend (easier setup)
2. **Test locally first** before deploying
3. **Check logs** if something fails
4. **Update CORS** after getting Vercel URL
5. **Use environment variables** for all URLs

---

## 🎓 Next Steps After Deployment

1. Add custom domain (Vercel)
2. Enable analytics (Vercel)
3. Set up monitoring (Railway/Render)
4. Configure file storage (S3 for production)
5. Add rate limiting (backend)
6. Set up error tracking (Sentry)

---

## 📞 Need Help?

- Vercel Docs: https://vercel.com/docs
- Railway Docs: https://docs.railway.app
- Render Docs: https://render.com/docs
- Project Issues: Check GitHub issues

---

**Ready to deploy? Start with `QUICK_DEPLOY.md`!** 🚀

