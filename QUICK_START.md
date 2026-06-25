# QUICK START GUIDE - Resume ATS Scorer

## 5-Minute Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Test Installation
```bash
python test_api.py
```
✅ Should see "ALL TESTS COMPLETED SUCCESSFULLY!"

### Step 3: Choose Your Interface

#### Option A: Interactive Streamlit UI
```bash
streamlit run app.py
```
- Open: http://localhost:8501
- Upload PDF resume
- Paste job description
- View 3 analysis modes:
  - Quick Score
  - Detailed Analysis (Technical + Soft Skills) 
  - Resume Extraction (Info + Recommendations)

#### Option B: REST API
```bash
python api.py
```
- Open: http://localhost:5000/api/health
- Use `/api/analyze` endpoint
- See API_DOCS.md for all endpoints

---

## Features You Get

### ✅ Skill Matching
- **13 Technical Skills** - Python, Web Dev, Flutter, ML/AI, etc.
- **10 Soft Skills** - Communication, Leadership, Teamwork, etc.

### ✅ Resume Parsing
- Extract: Name, Email, Phone, Experience, Education, Certifications

### ✅ Scoring
- Overall Score (0-100%)
- Technical Score (0-100%)
- Soft Skills Score (0-100%)

### ✅ Recommendations
- Actionable suggestions for improvement
- Identifies missing skills and information

### ✅ API Ready
- 5 REST endpoints
- JSON responses
- Production-ready

---

## Common Tasks

### Task 1: Score a Resume
```python
from utils.preprocess import clean_text
from utils.ats import calculate_detailed_score

resume = "Your resume text here..."
jd = "Job description here..."

resume_clean = clean_text(resume)
jd_clean = clean_text(jd)

scores = calculate_detailed_score(resume_clean, jd_clean)
print(f"Overall: {scores['overall_score']}%")
print(f"Technical: {scores['technical_score']}%")
print(f"Soft Skills: {scores['soft_skills_score']}%")
```

### Task 2: Extract Resume Info
```python
from utils.ats import extract_resume_info

info = extract_resume_info(resume_text)
print(f"Name: {info['name']}")
print(f"Email: {info['email']}")
print(f"Phone: {info['phone']}")
print(f"Experience: {info['years_of_experience']} years")
print(f"Education: {info['education']}")
print(f"Certifications: {info['certifications']}")
```

### Task 3: Get Recommendations
```python
from utils.ats import generate_recommendations

recommendations = generate_recommendations(
    resume_info, score_info, jd_text
)

for rec in recommendations:
    print(f"[{rec['type']}] {rec['message']}")
```

### Task 4: Call API
```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text": "Your resume here...",
    "job_description": "Job posting here..."
  }'
```

---

## Skill Categories

### Technical Skills (13)
1. Python Programming
2. Web Development
3. Flutter / Mobile
4. Data Science / AI/ML
5. Data Analytics
6. UI/UX Design
7. PHP
8. Cyber Security
9. MERN Stack
10. Java
11. Database
12. DevOps
13. Cloud Computing

### Soft Skills (10)
1. Communication
2. Teamwork
3. Leadership
4. Problem Solving
5. Time Management
6. Adaptability
7. Attention to Detail
8. Creativity
9. Customer Focus
10. Work Ethic

---

## Score Interpretation

| Score | Meaning | Color |
|-------|---------|-------|
| 90-100% | Excellent 🟢 |
| 70-89% | Good 🟡 |
| 50-69% | Fair 🟠 |
| 0-49% | Poor 🔴 |

---

## Troubleshooting

### Issue: "Unable to extract text from PDF"
**Solution**: Ensure Tesseract OCR is installed
- Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
- Linux: `sudo apt-get install tesseract-ocr`
- Mac: `brew install tesseract`

### Issue: Import errors
**Solution**: Reinstall dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Issue: Skills not detected
**Solution**: Check if keywords exist in resume and job description

### Issue: "Port already in use"
**Solution**: Use different port
```bash
streamlit run app.py --server.port 8502
# OR
python api.py --port 5001
```

---

## File Structure

```
resume_ats_scorer/
├── app.py              # Streamlit UI
├── api.py              # Flask REST API
├── test_api.py         # Tests
├── config.py           # Configuration
├── api_docs.py         # API Documentation
├── utils/
│   ├── ats.py          # Core logic
│   ├── parser.py       # PDF extraction
│   └── preprocess.py   # Text cleaning
├── requirements.txt    # Dependencies
├── .env.example        # Config template
├── README.md           # Full documentation
├── FEATURES.md         # Features guide
├── DEPLOYMENT.md       # Production setup
└── QUICK_START.md      # This file
```

---

## Next Steps

1. **Run Tests** → `python test_api.py`
2. **Try UI** → `streamlit run app.py`
3. **Try API** → `python api.py`
4. **Read More** → `README.md` or `FEATURES.md`
5. **Deploy** → `DEPLOYMENT.md`

---

## API Endpoints

```
GET  /api/health                 # Health check
POST /api/analyze                # Full analysis
POST /api/skills/technical       # Technical skills only
POST /api/skills/soft            # Soft skills only
POST /api/resume/extract         # Extract info from PDF
```

---

## Configuration

Copy `.env.example` to `.env` to customize:
```bash
cp .env.example .env
nano .env  # Edit as needed
```

---

## Examples

### Python Client
```python
import requests

url = 'http://localhost:5000/api/analyze'
data = {
    'resume_text': 'I have 5 years of Python experience...',
    'job_description': 'Looking for Python developer with Flask...'
}

response = requests.post(url, json=data)
result = response.json()

print(f"Score: {result['scores']['overall']}%")
print(f"Matched: {result['skills']['technical']['matched']}")
```

### cURL
```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text": "...",
    "job_description": "..."
  }' | jq
```

### JavaScript
```javascript
const data = {
  resume_text: 'My resume...',
  job_description: 'Job posting...'
};

fetch('http://localhost:5000/api/analyze', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(data)
})
.then(r => r.json())
.then(result => console.log(`Score: ${result.scores.overall}%`));
```

---

## Performance Tips

1. **Cache Results** - Store scores to avoid reprocessing
2. **Batch Process** - Process multiple resumes together
3. **Optimize Text** - Ensure resume is properly formatted
4. **Update Skills** - Add custom skills for your domain

---

## Key Features Summary

| Feature | Quick Score | Detailed | Extraction |
|---------|------------|----------|-----------|
| Overall Score | ✅ | ✅ | ✅ |
| Technical Skills | ✅ | ✅ | ✅ |
| Soft Skills | ❌ | ✅ | ❌ |
| Detailed Charts | ❌ | ✅ | ❌ |
| Resume Info | ❌ | ❌ | ✅ |
| Recommendations | ❌ | ❌ | ✅ |

---

## Support Resources

- **Full Documentation**: `README.md`
- **Features Guide**: `FEATURES.md`
- **Deployment Guide**: `DEPLOYMENT.md`
- **API Examples**: `test_api.py`
- **Configuration**: `.env.example`

---

**Ready to go!** 🚀
Start with: `streamlit run app.py`
