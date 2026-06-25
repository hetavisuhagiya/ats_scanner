"""
API Documentation - Resume ATS Scorer
Generated OpenAPI 3.0.0 Specification
"""

API_DOCS = {
    "openapi": "3.0.0",
    "info": {
        "title": "Resume ATS Scorer API",
        "description": "Industry-level Resume Analysis API with Technical and Soft Skills Matching",
        "version": "1.0.0",
        "contact": {
            "name": "API Support",
            "email": "support@resumeats.com"
        }
    },
    "servers": [
        {
            "url": "http://localhost:5000",
            "description": "Development server"
        },
        {
            "url": "https://api.resumeats.com",
            "description": "Production server"
        }
    ],
    "paths": {
        "/api/health": {
            "get": {
                "summary": "Health Check",
                "description": "Verify API is running and healthy",
                "tags": ["General"],
                "responses": {
                    "200": {
                        "description": "API is healthy",
                        "content": {
                            "application/json": {
                                "example": {
                                    "status": "healthy",
                                    "service": "Resume ATS Scorer API",
                                    "version": "1.0.0"
                                }
                            }
                        }
                    }
                }
            }
        },
        "/api/analyze": {
            "post": {
                "summary": "Analyze Resume against Job Description",
                "description": "Complete resume analysis with skills matching and recommendations",
                "tags": ["Analysis"],
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "resume_text": {
                                        "type": "string",
                                        "description": "Extracted resume text"
                                    },
                                    "job_description": {
                                        "type": "string",
                                        "description": "Job description text"
                                    }
                                },
                                "required": ["resume_text", "job_description"]
                            }
                        }
                    }
                },
                "responses": {
                    "200": {
                        "description": "Analysis completed successfully",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "success": {"type": "boolean"},
                                        "resume_info": {"type": "object"},
                                        "scores": {"type": "object"},
                                        "skills": {"type": "object"},
                                        "recommendations": {"type": "array"}
                                    }
                                }
                            }
                        }
                    },
                    "400": {
                        "description": "Invalid request",
                    },
                    "500": {
                        "description": "Server error"
                    }
                }
            }
        },
        "/api/skills/technical": {
            "post": {
                "summary": "Get Technical Skills Matching",
                "description": "Match technical skills only",
                "tags": ["Skills"],
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "resume_text": {"type": "string"},
                                    "job_description": {"type": "string"}
                                }
                            }
                        }
                    }
                },
                "responses": {
                    "200": {
                        "description": "Technical skills extracted",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "matched": {"type": "array"},
                                        "missing": {"type": "array"},
                                        "match_percentage": {"type": "number"}
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
        "/api/skills/soft": {
            "post": {
                "summary": "Get Soft Skills Matching",
                "description": "Match soft skills only",
                "tags": ["Skills"],
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "resume_text": {"type": "string"},
                                    "job_description": {"type": "string"}
                                }
                            }
                        }
                    }
                },
                "responses": {
                    "200": {
                        "description": "Soft skills extracted",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "matched": {"type": "array"},
                                        "missing": {"type": "array"},
                                        "match_percentage": {"type": "number"}
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
        "/api/resume/extract": {
            "post": {
                "summary": "Extract Resume Information",
                "description": "Extract contact info, education, certifications, experience",
                "tags": ["Resume"],
                "requestBody": {
                    "required": True,
                    "content": {
                        "multipart/form-data": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "file": {
                                        "type": "string",
                                        "format": "binary",
                                        "description": "PDF resume file"
                                    }
                                }
                            }
                        }
                    }
                },
                "responses": {
                    "200": {
                        "description": "Information extracted successfully",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "success": {"type": "boolean"},
                                        "extracted_info": {"type": "object"},
                                        "raw_text": {"type": "string"}
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    },
    "components": {
        "schemas": {
            "ResumeInfo": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "email": {"type": "string"},
                    "phone": {"type": "string"},
                    "years_of_experience": {"type": "integer"},
                    "education": {"type": "array", "items": {"type": "string"}},
                    "certifications": {"type": "array", "items": {"type": "string"}}
                }
            },
            "Scores": {
                "type": "object",
                "properties": {
                    "overall": {"type": "number"},
                    "technical": {"type": "number"},
                    "soft_skills": {"type": "number"}
                }
            },
            "Recommendation": {
                "type": "object",
                "properties": {
                    "type": {
                        "type": "string",
                        "enum": ["critical", "improvement", "contact", "education", "certification", "experience"]
                    },
                    "message": {"type": "string"}
                }
            }
        }
    }
}


# Usage example in Flask
def setup_swagger(app):
    """Setup Swagger UI for Flask app"""
    try:
        from flask_swagger_ui import get_swaggerui_blueprint
        
        SWAGGER_URL = "/api/docs"
        API_URL = "/api/swagger.json"
        
        swaggerui_blueprint = get_swaggerui_blueprint(
            SWAGGER_URL,
            API_URL,
            config={'app_name': "Resume ATS Scorer API"}
        )
        
        @app.route("/api/swagger.json")
        def swagger():
            return API_DOCS
        
        app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)
        
    except ImportError:
        print("Flask-Swagger-UI not installed. Skipping Swagger UI setup.")
