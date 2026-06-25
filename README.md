# Resume ATS Scorer - Industry Level API

A comprehensive resume analysis tool that matches technical & soft skills, extracts resume information, and provides industry-level recommendations for resume improvement.

## Features

### ✨ Core Features
- **Technical Skills Matching**: Match 13+ technical skill categories (Python, Web Dev, Flutter, ML/AI, etc.)
- **Soft Skills Matching**: Match 10+ soft skills (Communication, Leadership, Teamwork, etc.)
- **Resume Information Extraction**: Extract name, email, phone, experience, education, certifications
- **Industry Recommendations**: AI-powered suggestions for resume improvement
- **Multiple Score Metrics**: Overall score, technical score, soft skills score
- **Keyword Analysis**: Identify top keywords in resume

### 🚀 Deployment Options
- **Streamlit UI**: Interactive web interface with 3 analysis modes
- **Flask REST API**: Production-ready API endpoints
- **Batch Processing**: Process multiple resumes

## Project Structure

```
resume_ats_scorer/
├── app.py                 # Streamlit UI application
├── api.py                 # Flask REST API
├── requirements.txt       # Python dependencies
└── utils/
    ├── ats.py            # Core ATS logic & skill matching
    ├── parser.py         # PDF text extraction
    └── preprocess.py     # Text cleaning & preprocessing
```

## Installation

### Prerequisites
- Python 3.8+
- Tesseract OCR (for PDF processing)
- pip

### Setup Steps

1. **Clone/Navigate to project:**
```bash
cd resume_ats_scorer
```

2. **Create virtual environment:**
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Install Tesseract OCR:**
   - **Windows**: Download from https://github.com/UB-Mannheim/tesseract/wiki
   - **Linux**: `sudo apt-get install tesseract-ocr`
   - **Mac**: `brew install tesseract`

5. **Update Tesseract path in utils/parser.py** (if needed)

## Usage

### Option 1: Streamlit UI

Run the interactive web application:

```bash
streamlit run app.py
```

Access at: `http://localhost:8501`

**Features:**
- Upload Resume PDF
- Paste Job Description
- View:
  - Quick Score (Overall ATS Score)
  - Detailed Analysis (Technical + Soft Skills)
  - Resume Extraction (Info + Recommendations)

### Option 2: Flask REST API

Start the API server:

```bash
python api.py
```

Server runs at: `http://localhost:5000`

#### API Endpoints

##### 1. **Health Check**
```
GET /api/health
```
Response:
```json
{
  "status": "healthy",
  "service": "Resume ATS Scorer API",
  "version": "1.0.0"
}
```

##### 2. **Analyze Resume**
```
POST /api/analyze
```

**With JSON:**
```json
{
  "resume_text": "Your resume text here...",
  "job_description": "Job description text here..."
}
```

**With File (multipart):**
- `resume_file`: PDF file
- `job_description`: Text

**Response:**
```json
{
  "success": true,
  "resume_info": {
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+91-9876543210",
    "years_of_experience": 3,
    "education": ["BTECH", "MBA"],
    "certifications": ["AWS"]
  },
  "scores": {
    "overall": 78.5,
    "technical": 85.2,
    "soft_skills": 72.1
  },
  "skills": {
    "technical": {
      "matched": ["Python", "Web Development"],
      "missing": ["Docker", "Kubernetes"]
    },
    "soft_skills": {
      "matched": ["Communication", "Teamwork"],
      "missing": ["Leadership"]
    }
  },
  "category": "Full Stack Developer",
  "recommendations": [
    {
      "type": "improvement",
      "message": "Add these technical skills: Docker, Kubernetes"
    }
  ],
  "top_keywords": {
    "python": 5,
    "web": 4,
    "development": 3
  }
}
```

##### 3. **Technical Skills Only**
```
POST /api/skills/technical
```

Body:
```json
{
  "resume_text": "...",
  "job_description": "..."
}
```

##### 4. **Soft Skills Only**
```
POST /api/skills/soft
```

##### 5. **Extract Resume Info**
```
POST /api/resume/extract
```

Form Data:
- `file`: PDF file

## Skill Categories

### Technical Skills (13 Categories)
- Python Programming
- Web Development
- Flutter
- Data Science / AI/ML
- Data Analytics
- UI/UX Designing
- PHP
- Cyber Security
- MERN Stack
- Java
- Database
- DevOps
- Cloud Computing
- API Development

### Soft Skills (10 Categories)
- Communication
- Teamwork
- Leadership
- Problem Solving
- Time Management
- Adaptability
- Attention to Detail
- Creativity
- Customer Focus
- Work Ethic

## API Usage Examples

### Python Example
```python
import requests

url = "http://localhost:5000/api/analyze"

data = {
    "resume_text": "I have 5 years of Python programming experience...",
    "job_description": "Looking for Python developer with Flask experience"
}

response = requests.post(url, json=data)
result = response.json()

print(f"Overall Score: {result['scores']['overall']}%")
print(f"Matched Skills: {result['skills']['technical']['matched']}")
```

### JavaScript/Node.js Example
```javascript
const axios = require('axios');

const data = {
    resume_text: "I have 5 years of Python programming experience...",
    job_description: "Looking for Python developer with Flask experience"
};

axios.post('http://localhost:5000/api/analyze', data)
    .then(response => {
        console.log(`Overall Score: ${response.data.scores.overall}%`);
        console.log('Matched Skills:', response.data.skills.technical.matched);
    })
    .catch(error => console.error(error));
```

### cURL Example
```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text": "I have 5 years of Python programming experience...",
    "job_description": "Looking for Python developer with Flask experience"
  }'
```

## Recommendation Types

The API generates recommendations in these categories:

| Type | Meaning |
|------|---------|
| `critical` | Major issues affecting ATS score |
| `improvement` | Skills that should be added |
| `contact` | Missing contact information |
| `education` | Education details needed |
| `certification` | Add industry certifications |
| `experience` | Years of experience missing |

## Score Interpretation

- **90-100%**: Excellent match
- **70-89%**: Good match
- **50-69%**: Fair match
- **30-49%**: Poor match
- **0-29%**: Very poor match

## Deployment Considerations

### Production Setup
1. Use gunicorn/WSGI server instead of Flask dev server
2. Add authentication (API keys, OAuth)
3. Implement rate limiting
4. Use environment variables for configuration
5. Add database for storing results
6. Implement caching

### Docker Setup (Optional)
```dockerfile
FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "api.py"]
```

## Performance Tips

1. **Cache Common Patterns**: Store frequently matched skills
2. **Batch Processing**: Use async processing for multiple resumes
3. **Database**: Store results for analytics
4. **CDN**: Serve static UI assets efficiently

## Future Enhancements

- [ ] Advanced NLP for skill extraction
- [ ] ATS system integration (LinkedIn, Indeed)
- [ ] Resume formatting analysis
- [ ] AI-powered resume suggestions
- [ ] Multi-language support
- [ ] Resume scoring history
- [ ] Batch resume upload
- [ ] Export reports (PDF, CSV)

## Troubleshooting

### "Unable to extract text from PDF"
- Ensure Tesseract OCR is installed correctly
- Check PDF file format (scanned vs digital)

### "Skills not detected"
- Clean text might be removing important keywords
- Add custom skill aliases in `utils/ats.py`

### Port already in use
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9  # Linux/Mac
netstat -ano | findstr :5000   # Windows
```

## API Rate Limits

- Default: 100 requests per minute per IP
- Large files: May take 5-30 seconds depending on PDF quality

## Contributing

To add new skills:

1. Edit `TECHNICAL_SKILLS` or `SOFT_SKILLS` in `utils/ats.py`
2. Add skill label and aliases
3. Test with sample resumes

## License

MIT License - Open for commercial use

## Support

- Email: support@resumeats.com
- GitHub Issues: [Project Issues]
- Documentation: [Full Docs](https://github.com/resume-ats)

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Maintained by**: Resume ATS Team
