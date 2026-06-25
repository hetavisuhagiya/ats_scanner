#!/usr/bin/env python
"""
QUICK REFERENCE CARD - Resume ATS Scorer v1.0.0
Industry-Level Features & Usage Guide
"""

# ============================================================================
# 🎯 WHAT YOU GET NOW
# ============================================================================

FEATURES = {
    "Skill Matching": {
        "Technical": "13 categories (Python, Web Dev, ML/AI, etc.)",
        "Soft Skills": "10 categories (Communication, Leadership, etc.)",
    },
    "Resume Analysis": {
        "Extraction": "Name, Email, Phone, Experience, Education, Certifications",
        "Scoring": "Overall, Technical, Soft Skills (0-100% each)",
        "Recommendations": "AI-powered improvement suggestions",
    },
    "Interfaces": {
        "Streamlit UI": "Interactive web app with 3 modes",
        "REST API": "5 production-ready endpoints",
        "Python Library": "Import and use directly in code",
    },
}

# ============================================================================
# 🚀 QUICK START (Choose One)
# ============================================================================

QUICK_START = """
Option 1: STREAMLIT UI (Easiest)
    $ streamlit run app.py
    → http://localhost:8501

Option 2: REST API
    $ python api.py
    → http://localhost:5000/api/health

Option 3: PYTHON CODE
    from utils.ats import calculate_detailed_score
    scores = calculate_detailed_score(resume, jd)
"""

# ============================================================================
# 📊 SCORING EXPLAINED
# ============================================================================

SCORING_GUIDE = {
    "90-100%": "🟢 Excellent - Highly suitable",
    "70-89%": "🟡 Good - Well qualified",
    "50-69%": "🟠 Fair - Some gaps",
    "30-49%": "🔴 Poor - Significant gaps",
    "0-29%": "⚫ Very Poor - Major gaps",
}

# ============================================================================
# 🔧 KEY FUNCTIONS
# ============================================================================

FUNCTIONS = {
    "Calculate Score": "calculate_detailed_score(resume_text, jd_text)",
    "Match Technical": "find_technical_skills(resume_text, jd_text)",
    "Match Soft Skills": "find_soft_skills(resume_text, jd_text)",
    "Extract Info": "extract_resume_info(resume_text)",
    "Get Recommendations": "generate_recommendations(info, scores, jd)",
    "Get Keywords": "get_top_keywords(text, n=10)",
}

# ============================================================================
# 📁 IMPORTANT FILES
# ============================================================================

FILES = {
    "Getting Started": "QUICK_START.md (5 min setup)",
    "Full Guide": "README.md (comprehensive)",
    "Features": "FEATURES.md (detailed guide)",
    "Deployment": "DEPLOYMENT.md (production setup)",
    "Testing": "test_api.py (validate setup)",
}

# ============================================================================
# 🌐 API ENDPOINTS
# ============================================================================

API_ENDPOINTS = {
    "GET /api/health": "Check if API is running",
    "POST /api/analyze": "Complete analysis (skills + score + recommendations)",
    "POST /api/skills/technical": "Technical skills only",
    "POST /api/skills/soft": "Soft skills only",
    "POST /api/resume/extract": "Extract resume info from PDF",
}

# ============================================================================
# 💻 CODE EXAMPLES
# ============================================================================

EXAMPLE_1 = """
# Example 1: Quick Scoring
from utils.preprocess import clean_text
from utils.ats import calculate_detailed_score

resume = "I have 5 years of Python and web development experience..."
jd = "Looking for Python developer with Django and REST API skills"

resume_clean = clean_text(resume)
jd_clean = clean_text(jd)

scores = calculate_detailed_score(resume_clean, jd_clean)

print(f"Overall Score: {scores['overall_score']}%")
print(f"Technical: {scores['technical_score']}%")
print(f"Soft Skills: {scores['soft_skills_score']}%")
"""

EXAMPLE_2 = """
# Example 2: Extract Resume Info
from utils.ats import extract_resume_info

resume = "JOHN DOE, john@email.com, +91-9876543210..."

info = extract_resume_info(resume)

print(f"Name: {info['name']}")
print(f"Email: {info['email']}")
print(f"Phone: {info['phone']}")
print(f"Experience: {info['years_of_experience']} years")
print(f"Education: {info['education']}")
print(f"Certifications: {info['certifications']}")
"""

EXAMPLE_3 = """
# Example 3: REST API Call
import requests

response = requests.post(
    'http://localhost:5000/api/analyze',
    json={
        'resume_text': 'My resume...',
        'job_description': 'Job posting...'
    }
)

result = response.json()
print(f"Score: {result['scores']['overall']}%")
print(f"Recommendations: {result['recommendations']}")
"""

# ============================================================================
# ✅ CHECKLIST - GET STARTED
# ============================================================================

CHECKLIST = """
✅ Installation:
   - [ ] Run: pip install -r requirements.txt
   - [ ] Run: python test_api.py
   - [ ] Verify: All tests pass ✅

✅ Try UI:
   - [ ] Run: streamlit run app.py
   - [ ] Open: http://localhost:8501
   - [ ] Test with sample resume

✅ Try API:
   - [ ] Run: python api.py
   - [ ] Test endpoint: curl http://localhost:5000/api/health
   - [ ] Use code examples

✅ Explore:
   - [ ] Read: QUICK_START.md
   - [ ] Read: README.md
   - [ ] Read: FEATURES.md
"""

# ============================================================================
# 📚 SKILL CATEGORIES
# ============================================================================

TECHNICAL_SKILLS = [
    "Python Programming",
    "Web Development",
    "Flutter",
    "Data Science / AI/ML",
    "Data Analytics",
    "UI/UX Design",
    "PHP",
    "Cyber Security",
    "MERN Stack",
    "Java",
    "Database",
    "DevOps",
    "Cloud Computing",
]

SOFT_SKILLS = [
    "Communication",
    "Teamwork",
    "Leadership",
    "Problem Solving",
    "Time Management",
    "Adaptability",
    "Attention to Detail",
    "Creativity",
    "Customer Focus",
    "Work Ethic",
]

# ============================================================================
# 🎯 USE CASES
# ============================================================================

USE_CASES = {
    "Recruitment": "Screen hundreds of resumes against job descriptions",
    "Career Development": "Identify skill gaps for growth",
    "Resume Optimization": "Improve match for target roles",
    "HR Analytics": "Analyze candidate pool skills",
    "Job Matching": "Recommend positions to candidates",
}

# ============================================================================
# 📈 WHAT'S IMPROVED
# ============================================================================

IMPROVEMENTS = {
    "Skill Categories": "9 → 23 (13 technical + 10 soft)",
    "Analysis Modes": "1 → 3 (Quick, Detailed, Extraction)",
    "Scoring Metrics": "1 → 3 (Overall, Technical, Soft)",
    "API Endpoints": "0 → 5 (Production-ready)",
    "Documentation": "Basic → 5 comprehensive guides",
    "Lines of Code": "100 → 500+ (enhanced ats.py)",
    "Production Ready": "❌ → ✅",
}

# ============================================================================
# 🆘 TROUBLESHOOTING
# ============================================================================

TROUBLESHOOTING = {
    "Import errors": "pip install --upgrade -r requirements.txt",
    "Tesseract not found": "Install from https://github.com/UB-Mannheim/tesseract/wiki",
    "Port in use": "streamlit run app.py --server.port 8502",
    "PDF extraction fails": "Ensure PDF is not corrupted, try OCR",
}

# ============================================================================
# 🚀 NEXT STEPS
# ============================================================================

NEXT_STEPS = """
1. Run Tests
   python test_api.py

2. Start UI
   streamlit run app.py

3. Read Docs
   QUICK_START.md → README.md → FEATURES.md

4. Deploy
   Review DEPLOYMENT.md for production setup

5. Integrate
   Use REST API endpoints in your apps
"""

# ============================================================================
# 📞 QUICK REFERENCE
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("RESUME ATS SCORER v1.0.0 - QUICK REFERENCE")
    print("=" * 70)
    
    print("\n🚀 QUICK START:")
    print(QUICK_START)
    
    print("\n📊 SCORING GUIDE:")
    for score, meaning in SCORING_GUIDE.items():
        print(f"  {score}: {meaning}")
    
    print("\n🌐 API ENDPOINTS:")
    for endpoint, desc in API_ENDPOINTS.items():
        print(f"  {endpoint}")
        print(f"    └─ {desc}")
    
    print("\n✅ TECHNICAL SKILLS (13):")
    for i, skill in enumerate(TECHNICAL_SKILLS, 1):
        print(f"  {i:2}. {skill}")
    
    print("\n✅ SOFT SKILLS (10):")
    for i, skill in enumerate(SOFT_SKILLS, 1):
        print(f"  {i:2}. {skill}")
    
    print("\n📈 IMPROVEMENTS:")
    for item, change in IMPROVEMENTS.items():
        print(f"  {item}: {change}")
    
    print("\n📁 IMPORTANT FILES:")
    for category, file in FILES.items():
        print(f"  • {category}: {file}")
    
    print("\n" + "=" * 70)
    print("📖 Start with: QUICK_START.md")
    print("✅ All features ready for production use!")
    print("=" * 70)
