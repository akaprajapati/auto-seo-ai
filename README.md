## 🚀 Setup

### 1. Clone
git clone <repo>
cd auto-seo

### 2. Create config
cp applicationconfig.example.json applicationconfig.json

### 3. Install dependencies
pip install -r requirements.txt

### 4. Start Redis
docker run -d -p 6379:6379 redis

### 5. Run app
python run.py

### 6. API Docs
http://localhost:8000/docs