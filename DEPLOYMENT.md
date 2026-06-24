# 🚀 Deployment Guide

This guide covers deploying the PDF AI Chatbot to various platforms.

## 📋 Prerequisites

- GitHub account (for cloud deployments)
- Groq API key
- Project code pushed to GitHub

## 1. Streamlit Cloud (Recommended)

### Steps:

1. **Push to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Deploy on Streamlit Cloud**:
   - Go to https://streamlit.io/cloud
   - Click "New app"
   - Select your GitHub repository and `app.py`
   - Click "Deploy"

3. **Set Secrets**:
   - In the app settings, click "Secrets" (hamburger menu → Secrets)
   - Add your environment variables:
     ```
     GROQ_API_KEY = your_api_key_here
     ```

4. **Share the URL**:
   - Your app will be live at `https://[your-username]-pdf-chatbot.streamlit.app`

### Considerations:
- Free tier: 1 GB storage, limited CPU
- Pro/Business: More resources and features
- Files persist in `/tmp` directory
- Logs available in settings

## 2. Railway

### Steps:

1. **Install Railway CLI**:
   ```bash
   npm i -g @railway/cli
   ```

2. **Create and Deploy**:
   ```bash
   railway login
   railway init
   railway link
   railway up
   ```

3. **Set Environment Variables**:
   ```bash
   railway variables set GROQ_API_KEY=your_key_here
   ```

4. **Access Your App**:
   - Railway will provide a public URL
   - Monitor in the dashboard

## 3. Render

### Steps:

1. **Create `render.yaml`**:
   ```yaml
   services:
     - type: web
       name: pdf-chatbot
       runtime: python
       buildCommand: "pip install -r requirements.txt"
       startCommand: "streamlit run app.py --server.port=$PORT"
       envVars:
         - key: GROQ_API_KEY
           scope: run
   ```

2. **Push to GitHub**

3. **Create Service on Render**:
   - Connect your GitHub repo
   - Select deployment branch
   - Add environment variables in dashboard
   - Deploy

## 4. Docker Deployment

### Local Docker:
```bash
docker build -t pdf-chatbot .
docker run -p 8501:8501 -e GROQ_API_KEY=your_key pdf-chatbot
```

### Docker Hub:
```bash
docker login
docker tag pdf-chatbot:latest yourusername/pdf-chatbot:latest
docker push yourusername/pdf-chatbot:latest
```

## 5. Heroku

### Steps:

1. **Install Heroku CLI**

2. **Create app**:
   ```bash
   heroku login
   heroku create your-app-name
   ```

3. **Set config vars**:
   ```bash
   heroku config:set GROQ_API_KEY=your_key
   ```

4. **Deploy**:
   ```bash
   git push heroku main
   ```

5. **View logs**:
   ```bash
   heroku logs --tail
   ```

## 6. AWS

### Using Lambda + API Gateway:

1. Create Lambda function with Python 3.11
2. Upload code as ZIP
3. Set environment variables
4. Configure API Gateway trigger
5. Deploy with SAM or CloudFormation

**Note**: Streamlit on Lambda requires custom buildpacks and may have limitations.

### Using EC2:

1. Launch EC2 instance (Ubuntu 22.04)
2. SSH into instance
3. Clone repo and run setup.sh
4. Set up Nginx reverse proxy
5. Use systemd service for auto-restart

## 7. DigitalOcean

### App Platform:
1. Connect GitHub repo
2. Select `app.py` as entry point
3. Add environment variables
4. Deploy

### Droplet:
1. Create Ubuntu droplet
2. Follow EC2 steps above
3. Configure firewall rules

## 🔒 Security Checklist

- [ ] API key never committed to git
- [ ] `.env` in `.gitignore`
- [ ] Secrets set in deployment platform
- [ ] HTTPS enabled (automatic on most platforms)
- [ ] Input validation enabled
- [ ] Rate limiting configured
- [ ] Logs monitored for errors

## 📊 Monitoring

### Streamlit Cloud:
- Built-in logs and metrics
- Analytics dashboard
- Error tracking

### Railway/Render:
- Real-time logs
- Deployment history
- Auto-rollback capabilities

### Custom Servers:
```bash
# Monitor with pm2
npm install -g pm2
pm2 start "streamlit run app.py" --name pdf-chatbot
pm2 logs pdf-chatbot
```

## 💾 Data Persistence

### Session Files:
- Stored in `/app/session_*.json`
- Docker volumes: Mount for persistence
- Cloud: Use managed databases for production

### Vector Database:
- FAISS index rebuilt on each session
- For production: Use cloud vector DB (Pinecone, Weaviate)

## 🆘 Troubleshooting

### "Module not found" errors:
```bash
pip install -r requirements.txt
```

### OCR not working in Docker:
- Tesseract is pre-installed in Dockerfile
- For custom Docker, add: `RUN apt-get install tesseract-ocr`

### Memory issues:
- Reduce chunk size in vector_store.py
- Use smaller embedding models
- Stream responses for large PDFs

### Slow responses:
- Increase LLM timeout
- Reduce k in retrieval (top-5 → top-3)
- Use faster Groq model

## 📈 Performance Tips

1. **Caching**:
   - Streamlit caches file uploads
   - Cache embeddings

2. **Optimization**:
   - Use smaller chunks for faster retrieval
   - Batch process uploads
   - Compress session files

3. **Scaling**:
   - Load balance multiple instances
   - Use managed vector DB
   - Cache embeddings globally

## 💰 Cost Estimates

| Platform | Free Tier | Cost |
|----------|-----------|------|
| Streamlit | 1 GB, 1 app | $5/month |
| Railway | $5 credit | $5+/month |
| Render | 15GB bandwidth | $7/month |
| Heroku | None | $7-50/month |
| AWS Free | 12 months | $0.50+/month |
| DigitalOcean | None | $6+/month |

---

For detailed platform-specific documentation, refer to official guides.
