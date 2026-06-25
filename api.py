"""
Resume ATS Scorer API
Industry-level Flask API for resume scoring and analysis
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from werkzeug.utils import secure_filename
import os

from utils.parser import extract_text
from utils.preprocess import clean_text
from utils.ats import (
    calculate_detailed_score,
    find_technical_skills,
    find_soft_skills,
    extract_resume_info,
    generate_recommendations,
    get_top_keywords,
    predict_category
)

app = Flask(__name__)
CORS(app)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}

# Create upload folder
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Resume ATS Scorer API',
        'version': '1.0.0'
    }), 200


@app.route('/api/analyze', methods=['POST'])
def analyze_resume():
    """
    Main endpoint to analyze resume against job description
    
    Expected JSON:
    {
        "resume_text": "string (extracted from PDF or pasted)",
        "job_description": "string"
    }
    
    OR multipart form with:
    - resume_file: PDF file
    - job_description: text field
    """
    
    try:
        # Handle file upload or direct text
        resume_text = None
        
        if 'resume_file' in request.files:
            file = request.files['resume_file']
            if file and allowed_file(file.filename):
                resume_text = extract_text(file)
            else:
                return jsonify({'error': 'Invalid file format. Only PDF allowed.'}), 400
        elif 'resume_text' in request.json:
            resume_text = request.json.get('resume_text', '').strip()
        else:
            return jsonify({'error': 'Resume text or file required'}), 400
        
        # Get job description
        jd_text = request.json.get('job_description', '').strip() if request.json else request.form.get('job_description', '').strip()
        
        if not resume_text:
            return jsonify({'error': 'Unable to extract text from resume'}), 400
        
        if not jd_text:
            return jsonify({'error': 'Job description is required'}), 400
        
        # Clean texts
        resume_clean = clean_text(resume_text)
        jd_clean = clean_text(jd_text)
        
        # Extract resume information
        resume_info = extract_resume_info(resume_text)
        
        # Calculate detailed scores
        score_info = calculate_detailed_score(resume_clean, jd_clean)
        
        # Generate recommendations
        recommendations = generate_recommendations(resume_info, score_info, jd_clean)
        
        # Prepare response
        response = {
            'success': True,
            'resume_info': resume_info,
            'scores': {
                'overall': score_info['overall_score'],
                'technical': score_info['technical_score'],
                'soft_skills': score_info['soft_skills_score'],
            },
            'skills': {
                'technical': {
                    'matched': score_info['matched_technical'],
                    'missing': score_info['missing_technical'],
                },
                'soft_skills': {
                    'matched': score_info['matched_soft_skills'],
                    'missing': score_info['missing_soft_skills'],
                }
            },
            'category': predict_category(resume_clean),
            'recommendations': recommendations,
            'top_keywords': dict(get_top_keywords(resume_clean, 10))
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/skills/technical', methods=['POST'])
def get_technical_skills():
    """Get technical skills matching"""
    try:
        data = request.json
        resume_text = data.get('resume_text', '')
        jd_text = data.get('job_description', '')
        
        if not resume_text or not jd_text:
            return jsonify({'error': 'Resume and job description required'}), 400
        
        resume_clean = clean_text(resume_text)
        jd_clean = clean_text(jd_text)
        
        matched, missing = find_technical_skills(resume_clean, jd_clean)
        
        return jsonify({
            'matched': matched,
            'missing': missing,
            'match_percentage': round((len(matched) / (len(matched) + len(missing)) * 100), 2) if (len(matched) + len(missing)) > 0 else 0
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/skills/soft', methods=['POST'])
def get_soft_skills():
    """Get soft skills matching"""
    try:
        data = request.json
        resume_text = data.get('resume_text', '')
        jd_text = data.get('job_description', '')
        
        if not resume_text or not jd_text:
            return jsonify({'error': 'Resume and job description required'}), 400
        
        resume_clean = clean_text(resume_text)
        jd_clean = clean_text(jd_text)
        
        matched, missing = find_soft_skills(resume_clean, jd_clean)
        
        return jsonify({
            'matched': matched,
            'missing': missing,
            'match_percentage': round((len(matched) / (len(matched) + len(missing)) * 100), 2) if (len(matched) + len(missing)) > 0 else 0
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/resume/extract', methods=['POST'])
def extract_resume():
    """Extract resume information"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'Resume file required'}), 400
        
        file = request.files['file']
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only PDF files allowed'}), 400
        
        resume_text = extract_text(file)
        
        if not resume_text:
            return jsonify({'error': 'Unable to extract text from PDF'}), 400
        
        resume_info = extract_resume_info(resume_text)
        
        return jsonify({
            'success': True,
            'extracted_info': resume_info,
            'raw_text': resume_text[:500] + '...' if len(resume_text) > 500 else resume_text
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'error': 'Endpoint not found',
        'available_endpoints': [
            'GET /api/health',
            'POST /api/analyze',
            'POST /api/skills/technical',
            'POST /api/skills/soft',
            'POST /api/resume/extract'
        ]
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        threaded=True
    )
