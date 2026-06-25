import re
from collections import Counter

# TECHNICAL SKILLS
TECHNICAL_SKILLS = [
    ("python programming", ["python programming", "python", "py", "programming"]),
    ("web development", ["web development", "html", "css", "javascript", "frontend", "backend", "react", "django", "flask", "node.js", "nodejs", "asp.net", "vue.js", "angular"]),
    ("flutter", ["flutter", "dart", "mobile development"]),
    ("data science / ai/ml", ["data science", "ai", "ml", "machine learning", "artificial intelligence", "deep learning", "pandas", "numpy", "scikit", "scikit learn", "tensorflow", "keras", "pytorch"]),
    ("data analytics", ["data analytics", "analytics", "sql", "excel", "tableau", "power bi", "big data", "spark"]),
    ("ui/ux designing", ["ui ux", "ui/ux", "ux designing", "ui designing", "figma", "wireframe", "prototype", "design", "adobe xd", "sketch"]),
    ("php", ["php", "laravel", "symfony", "wordpress"]),
    ("cyber security", ["cyber security", "ethical hacking", "penetration testing", "network security", "security", "siem", "firewalls"]),
    ("mern stack", ["mern stack", "mern", "mongodb", "express", "react", "node.js", "nodejs"]),
    ("java", ["java", "spring boot", "j2ee", "maven", "junit"]),
    ("database", ["database", "mongodb", "mysql", "postgresql", "oracle", "sql server", "nosql"]),
    ("devops", ["devops", "docker", "kubernetes", "jenkins", "ci/cd", "aws", "azure", "gcp", "terraform"]),
    ("cloud computing", ["cloud", "aws", "azure", "gcp", "cloud computing", "lambda", "ec2"]),
    ("api development", ["api", "rest api", "graphql", "soap", "microservices", "fastapi"]),
]

# SOFT SKILLS
SOFT_SKILLS = [
    ("communication", ["communication", "excellent communication", "written communication", "verbal communication", "presentation"]),
    ("teamwork", ["teamwork", "team player", "collaboration", "collaborative", "cross functional", "cross-functional"]),
    ("leadership", ["leadership", "leader", "team lead", "mentor", "mentoring", "delegation"]),
    ("problem solving", ["problem solving", "analytical", "critical thinking", "troubleshooting", "logical thinking"]),
    ("time management", ["time management", "multitasking", "efficient", "organized", "organization"]),
    ("adaptability", ["adaptability", "flexible", "flexibility", "adaptive", "quick learner", "fast learner"]),
    ("attention to detail", ["attention to detail", "detail oriented", "meticulous", "precision"]),
    ("creativity", ["creativity", "creative", "innovation", "innovative", "out of the box"]),
    ("customer focus", ["customer service", "customer focus", "customer centric", "client handling"]),
    ("work ethic", ["work ethic", "dedicated", "commitment", "reliable", "hardworking"]),
]

SKILL_GROUPS = TECHNICAL_SKILLS + SOFT_SKILLS


def normalize_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def contains_any_phrase(text, phrases):
    text_norm = normalize_text(text)
    words = set(text_norm.split())

    for phrase in phrases:
        phrase_norm = normalize_text(phrase)

        if " " in phrase_norm:
            if phrase_norm in text_norm:
                return True
            continue

        if phrase_norm in words:
            return True

    return False


def find_skills(resume_text, jd_text):
    resume_norm = normalize_text(resume_text)
    jd_norm = normalize_text(jd_text)

    matched = []
    missing = []

    for skill_label, aliases in SKILL_GROUPS:
        if not contains_any_phrase(jd_norm, [skill_label] + aliases):
            continue

        if contains_any_phrase(resume_norm, aliases):
            matched.append(skill_label)
        else:
            missing.append(skill_label)

    return list(dict.fromkeys(matched)), list(dict.fromkeys(missing))


def calculate_score(resume, jd):
   
    matched, missing = find_skills(resume, jd)
    
    total_jd_skills = len(matched) + len(missing)
    
    if total_jd_skills == 0:
        return 0.0
        
    score = round((len(matched) / total_jd_skills) * 100, 2)
    return score


def get_top_keywords(text, n=20):
    words = re.findall(r'\b\w+\b', text.lower())
    freq = Counter(words)
    return freq.most_common(n)


def predict_category(text):

    text = text.lower()

    if "machine learning" in text or "pandas" in text or "data science" in text:
        return "Data Science"
    elif "html" in text or "css" in text or "javascript" in text:
        return "Web Developer"
    elif "tensorflow" in text or "ai" in text or "artificial intelligence" in text:
        return "AI Engineer"
    else:
        return "General"


# ==================== SOFT SKILLS MATCHING ====================

def find_soft_skills(resume_text, jd_text):
    """Find matched and missing soft skills from resume vs job description"""
    resume_norm = normalize_text(resume_text)
    jd_norm = normalize_text(jd_text)
    
    matched_soft = []
    missing_soft = []
    
    for skill_label, aliases in SOFT_SKILLS:
        if not contains_any_phrase(jd_norm, [skill_label] + aliases):
            continue
        
        if contains_any_phrase(resume_norm, aliases):
            matched_soft.append(skill_label)
        else:
            missing_soft.append(skill_label)
    
    return list(dict.fromkeys(matched_soft)), list(dict.fromkeys(missing_soft))


def find_technical_skills(resume_text, jd_text):
    """Find matched and missing technical skills from resume vs job description"""
    resume_norm = normalize_text(resume_text)
    jd_norm = normalize_text(jd_text)
    
    matched_tech = []
    missing_tech = []
    
    for skill_label, aliases in TECHNICAL_SKILLS:
        if not contains_any_phrase(jd_norm, [skill_label] + aliases):
            continue
        
        if contains_any_phrase(resume_norm, aliases):
            matched_tech.append(skill_label)
        else:
            missing_tech.append(skill_label)
    
    return list(dict.fromkeys(matched_tech)), list(dict.fromkeys(missing_tech))


# ==================== RESUME INFORMATION EXTRACTION ====================

def extract_email(text):
    """Extract email address from text"""
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    matches = re.findall(pattern, text)
    return matches[0] if matches else None


def extract_phone(text):
    """Extract phone number from text.
    
    Looks for patterns:
    1. +91-XXXX-XXXX-XXXX (Indian format)
    2. (XXX) XXX-XXXX (US format)
    3. XXXXXXXXXX (10+ digit standalone number)
    
    Avoids extracting numbers from emails or URLs.
    """
    # Remove email addresses to avoid matching year parts
    text_clean = re.sub(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', '', text)
    # Remove URLs
    text_clean = re.sub(r'https?://\S+', '', text_clean)
    
    # Pattern 1: +91-XXXX-XXXX-XXXX or +1-XXX-XXX-XXXX (country code format)
    match = re.search(r'\+\d{1,3}[-\s.]?\d{2,4}[-\s.]?\d{2,4}[-\s.]?\d{2,4}', text_clean)
    if match:
        return match.group(0).strip()
    
    # Pattern 2: (XXX) XXX-XXXX or (XXX)XXX-XXXX
    match = re.search(r'\(\d{3}\)\s?\d{3}[-\s]?\d{4}', text_clean)
    if match:
        return match.group(0).strip()
    
    # Pattern 3: Standalone 10-digit or longer number (word boundary)
    # But make sure it's not in the middle of a sentence
    matches = re.findall(r'\b\d{10,}\b', text_clean)
    if matches:
        # Return longest match (more likely to be complete phone number)
        return max(matches, key=len)
    
    return None


def extract_name(text):
    """Extract name from resume.

    Strategy:
    1. If an email exists, derive a name from the local-part (before @).
    2. Otherwise scan first 10 lines for a short line (2-4 words) that looks like a name
       (letters and spaces, few digits) and return a title-cased value.
    3. Fall back to 'Not found'.
    """
    # Try deriving from email
    email = extract_email(text)
    if email:
        local = email.split('@')[0]
        # replace separators with spaces and remove numbers
        local = re.sub(r'[._\-]+', ' ', local)
        local = re.sub(r'\d+', '', local).strip()
        if 2 <= len(local.split()) <= 4:
            return ' '.join([w.capitalize() for w in local.split()])

    # Scan first lines for a likely name
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    for line in lines[:10]:
        # ignore lines that look like titles or contain too many non-letters
        if any(ch.isdigit() for ch in line):
            continue
        words = line.split()
        if 2 <= len(words) <= 4:
            # accept if most tokens are alphabetic
            alpha_tokens = sum(1 for w in words if re.match(r"^[A-Za-z'-]+$", w))
            if alpha_tokens >= len(words) - 0:
                # title case and return
                return ' '.join([w.capitalize() for w in words])

    return "Not found"


def extract_years_of_experience(text):
    """Extract years of experience from resume"""
    patterns = [
        r'(\d+)\+?\s*(?:years?|yrs?)\s+(?:of\s+)?experience',
        r'experience:?\s+(\d+)\s*(?:years?|yrs?)',
    ]
    for pattern in patterns:
        matches = re.findall(pattern, text.lower())
        if matches:
            return int(matches[0])
    return 0


def extract_education(text):
    """Extract education qualifications"""
    education_keywords = [
        'bachelor', 'b.tech', 'btech', 'b.e', 'be',
        'master', 'm.tech', 'mtech', 'mba', 'm.e', 'me',
        'phd', 'ph.d', 'diploma', 'associate',
        'bsc', 'b.sc', 'msc', 'm.sc', 'bca', 'mca',
        'b.a', 'ba', 'm.a', 'ma',
    ]
    
    education = []
    text_lower = text.lower()
    
    for keyword in education_keywords:
        if keyword in text_lower:
            education.append(keyword.upper())
    
    return list(set(education))


def extract_certifications(text):
    """Extract certifications and certifying bodies"""
    cert_keywords = [
        'certified', 'certification', 'aws', 'azure', 'gcp',
        'oracle', 'comptia', 'cisco', 'google', 'microsoft',
        'ibm', 'redhat', 'scrum', 'ccna', 'ccnp', 'ccie',
        'security+', 'security plus', 'cissp', 'cism'
    ]
    
    certifications = []
    text_lower = text.lower()
    
    for cert in cert_keywords:
        if cert in text_lower:
            certifications.append(cert.upper())
    
    return list(set(certifications))


def extract_resume_info(text):
    """Extract all important resume information"""
    info = {
        'name': extract_name(text),
        'email': extract_email(text),
        'phone': extract_phone(text),
        'years_of_experience': extract_years_of_experience(text),
        'education': extract_education(text),
        'certifications': extract_certifications(text),
    }
    return info


# ==================== SCORING AND RECOMMENDATIONS ====================

def calculate_detailed_score(resume_text, jd_text):
    """Calculate detailed ATS score with technical and soft skills breakdown"""
    matched_tech, missing_tech = find_technical_skills(resume_text, jd_text)
    matched_soft, missing_soft = find_soft_skills(resume_text, jd_text)
    
    total_tech = len(matched_tech) + len(missing_tech)
    total_soft = len(matched_soft) + len(missing_soft)
    total = total_tech + total_soft
    
    if total == 0:
        return {
            'overall_score': 0.0,
            'technical_score': 0.0,
            'soft_skills_score': 0.0,
        }
    
    tech_score = (len(matched_tech) / total_tech * 100) if total_tech > 0 else 0
    soft_score = (len(matched_soft) / total_soft * 100) if total_soft > 0 else 0
    overall_score = ((len(matched_tech) + len(matched_soft)) / total * 100)
    
    return {
        'overall_score': round(overall_score, 2),
        'technical_score': round(tech_score, 2),
        'soft_skills_score': round(soft_score, 2),
        'matched_technical': matched_tech,
        'missing_technical': missing_tech,
        'matched_soft_skills': matched_soft,
        'missing_soft_skills': missing_soft,
    }


def generate_recommendations(resume_info, score_info, jd_text):
    """Generate industry-level recommendations for resume improvement"""
    recommendations = []
    
    # Check years of experience
    if score_info['overall_score'] < 50:
        recommendations.append({
            'type': 'critical',
            'message': 'Low ATS score. Update resume with missing technical skills and soft skills.',
        })
    
    # Check technical skills gap
    if len(score_info['missing_technical']) > 0:
        recommendations.append({
            'type': 'improvement',
            'message': f"Add these technical skills: {', '.join(score_info['missing_technical'][:3])}",
        })
    
    # Check soft skills gap
    if len(score_info['missing_soft_skills']) > 0:
        recommendations.append({
            'type': 'improvement',
            'message': f"Highlight these soft skills: {', '.join(score_info['missing_soft_skills'][:2])}",
        })
    
    # Check contact information
    if not resume_info['email']:
        recommendations.append({
            'type': 'contact',
            'message': 'Missing email address. Add professional email.',
        })
    
    if not resume_info['phone']:
        recommendations.append({
            'type': 'contact',
            'message': 'Missing phone number. Add contact number.',
        })
    
    # Check education
    if not resume_info['education']:
        recommendations.append({
            'type': 'education',
            'message': 'Education details not clearly mentioned. Add degree and institution.',
        })
    
    # Check certifications
    if not resume_info['certifications']:
        recommendations.append({
            'type': 'certification',
            'message': 'No certifications mentioned. Add relevant industry certifications.',
        })
    
    # Check experience
    if resume_info['years_of_experience'] == 0:
        recommendations.append({
            'type': 'experience',
            'message': 'Years of experience not clearly mentioned. Add to resume.',
        })
    
    return recommendations