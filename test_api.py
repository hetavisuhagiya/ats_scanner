"""
Test script for Resume ATS Scorer API
Run this to validate the system
"""

import json
from utils.preprocess import clean_text
from utils.ats import (
    calculate_detailed_score,
    find_technical_skills,
    find_soft_skills,
    extract_resume_info,
    generate_recommendations,
    get_top_keywords
)

# Sample resume text
SAMPLE_RESUME = """
JOHN DOE
john.doe@gmail.com
+91-9876543210

PROFESSIONAL SUMMARY
Highly skilled Full Stack Developer with 5 years of experience in web development
and software engineering. Excellent communication and problem-solving abilities.

TECHNICAL SKILLS
Python Programming, JavaScript, React, Node.js, Django, Flask, MongoDB, SQL
AWS, Docker, Git, REST APIs, HTML, CSS, Problem Solving

SOFT SKILLS
Leadership, Teamwork, Communication, Time Management, Adaptability
Attention to Detail, Customer Focus

EXPERIENCE
Senior Developer - Tech Company (2022-Present)
- Led a team of 5 developers
- Developed REST APIs using Flask and Node.js
- Implemented microservices architecture with Docker

Full Stack Developer - StartUp (2019-2022)
- Built responsive web applications using React
- Managed databases with MongoDB and MySQL
- Mentored junior developers

EDUCATION
B.Tech in Computer Science - XYZ University (2019)
M.Tech in Software Engineering - ABC University (2021)

CERTIFICATIONS
AWS Solutions Architect Certified
Docker Certified Associate
"""

# Sample job description
SAMPLE_JD = """
We are looking for a Full Stack Developer with the following requirements:

Required Skills:
- Python programming
- Web Development (React, Node.js)
- API Development (REST APIs)
- Database Management (SQL, MongoDB)
- DevOps (Docker, Kubernetes)

Preferred Skills:
- Cloud Computing (AWS, GCP)
- Soft Skills: Communication, Leadership, Teamwork
- Problem Solving Abilities

Experience: 3-5 years

Education: B.Tech or equivalent
Certifications: AWS or GCP certification preferred
"""


def test_technical_skills():
    """Test technical skills matching"""
    print("\n" + "="*50)
    print("TEST 1: Technical Skills Matching")
    print("="*50)
    
    resume_clean = clean_text(SAMPLE_RESUME)
    jd_clean = clean_text(SAMPLE_JD)
    
    matched, missing = find_technical_skills(resume_clean, jd_clean)
    
    print(f"\n✅ Matched Technical Skills: {len(matched)}")
    for skill in matched:
        print(f"   • {skill}")
    
    print(f"\n❌ Missing Technical Skills: {len(missing)}")
    for skill in missing:
        print(f"   • {skill}")


def test_soft_skills():
    """Test soft skills matching"""
    print("\n" + "="*50)
    print("TEST 2: Soft Skills Matching")
    print("="*50)
    
    resume_clean = clean_text(SAMPLE_RESUME)
    jd_clean = clean_text(SAMPLE_JD)
    
    matched, missing = find_soft_skills(resume_clean, jd_clean)
    
    print(f"\n✅ Matched Soft Skills: {len(matched)}")
    for skill in matched:
        print(f"   • {skill}")
    
    print(f"\n❌ Missing Soft Skills: {len(missing)}")
    for skill in missing:
        print(f"   • {skill}")


def test_detailed_scoring():
    """Test detailed scoring"""
    print("\n" + "="*50)
    print("TEST 3: Detailed Scoring")
    print("="*50)
    
    resume_clean = clean_text(SAMPLE_RESUME)
    jd_clean = clean_text(SAMPLE_JD)
    
    scores = calculate_detailed_score(resume_clean, jd_clean)
    
    print(f"\n📊 Overall Score: {scores['overall_score']}%")
    print(f"💻 Technical Score: {scores['technical_score']}%")
    print(f"🤝 Soft Skills Score: {scores['soft_skills_score']}%")
    
    # Score interpretation
    overall = scores['overall_score']
    if overall >= 90:
        rating = "🟢 Excellent Match"
    elif overall >= 70:
        rating = "🟡 Good Match"
    elif overall >= 50:
        rating = "🟠 Fair Match"
    else:
        rating = "🔴 Poor Match"
    
    print(f"\n{rating}")


def test_resume_extraction():
    """Test resume information extraction"""
    print("\n" + "="*50)
    print("TEST 4: Resume Information Extraction")
    print("="*50)
    
    info = extract_resume_info(SAMPLE_RESUME)
    
    print(f"\n📋 Personal Information:")
    print(f"   Name: {info['name']}")
    print(f"   Email: {info['email']}")
    print(f"   Phone: {info['phone']}")
    
    print(f"\n🎓 Professional Details:")
    print(f"   Years of Experience: {info['years_of_experience']}")
    print(f"   Education: {', '.join(info['education']) if info['education'] else 'None'}")
    print(f"   Certifications: {', '.join(info['certifications']) if info['certifications'] else 'None'}")


def test_recommendations():
    """Test recommendation generation"""
    print("\n" + "="*50)
    print("TEST 5: AI-Powered Recommendations")
    print("="*50)
    
    resume_clean = clean_text(SAMPLE_RESUME)
    jd_clean = clean_text(SAMPLE_JD)
    info = extract_resume_info(SAMPLE_RESUME)
    scores = calculate_detailed_score(resume_clean, jd_clean)
    
    recommendations = generate_recommendations(info, scores, jd_clean)
    
    print(f"\n💡 Recommendations: {len(recommendations)} found")
    
    if recommendations:
        for i, rec in enumerate(recommendations, 1):
            emoji = {
                'critical': '🔴',
                'improvement': '🟡',
                'contact': '📞',
                'education': '🎓',
                'certification': '🏆',
                'experience': '💼'
            }.get(rec['type'], '💬')
            
            print(f"\n{i}. {emoji} [{rec['type'].upper()}]")
            print(f"   {rec['message']}")
    else:
        print("\n✅ No recommendations - Resume looks great!")


def test_keywords():
    """Test keyword extraction"""
    print("\n" + "="*50)
    print("TEST 6: Top Keywords Analysis")
    print("="*50)
    
    resume_clean = clean_text(SAMPLE_RESUME)
    keywords = get_top_keywords(resume_clean, 10)
    
    print(f"\n🔑 Top 10 Keywords:")
    for i, (keyword, freq) in enumerate(keywords, 1):
        print(f"   {i:2}. {keyword:15} - {freq} occurrences")


def test_api_response_format():
    """Test API response format"""
    print("\n" + "="*50)
    print("TEST 7: API Response Format")
    print("="*50)
    
    resume_clean = clean_text(SAMPLE_RESUME)
    jd_clean = clean_text(SAMPLE_JD)
    info = extract_resume_info(SAMPLE_RESUME)
    scores = calculate_detailed_score(resume_clean, jd_clean)
    recommendations = generate_recommendations(info, scores, jd_clean)
    
    response = {
        'success': True,
        'resume_info': info,
        'scores': {
            'overall': scores['overall_score'],
            'technical': scores['technical_score'],
            'soft_skills': scores['soft_skills_score'],
        },
        'skills': {
            'technical': {
                'matched': scores['matched_technical'][:3],  # Show first 3
                'missing': scores['missing_technical'][:3],
            },
            'soft_skills': {
                'matched': scores['matched_soft_skills'][:3],
                'missing': scores['missing_soft_skills'][:3],
            }
        },
        'recommendations_count': len(recommendations),
        'top_keywords': dict(get_top_keywords(resume_clean, 5))
    }
    
    print("\n📤 Sample API Response (JSON):")
    print(json.dumps(response, indent=2))


def run_all_tests():
    """Run all tests"""
    print("\n")
    print("🧪 RESUME ATS SCORER - COMPREHENSIVE TEST SUITE")
    print("="*50)
    print(f"Testing with sample resume and job description")
    print("="*50)
    
    try:
        test_technical_skills()
        test_soft_skills()
        test_detailed_scoring()
        test_resume_extraction()
        test_recommendations()
        test_keywords()
        test_api_response_format()
        
        print("\n" + "="*50)
        print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
        print("="*50)
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_all_tests()
