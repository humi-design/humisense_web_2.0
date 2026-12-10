import os
from datetime import timedelta


class Config:
    """Base configuration."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'd66db1eefe8e625a28384a54e0f4de3ead9008c083cf75097cc4613d8b842bf5')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///humisense.db')
    
    # SQLAlchemy engine options - fixes MySQL "server has gone away" error
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_pre_ping': True,      # Verify connections before using
        'pool_recycle': 2800,       # Recycle connections after 2800 seconds (less than MySQL timeout)
        'pool_timeout': 30,         # Wait up to 30 seconds for a connection
        'pool_size': 10,            # Number of connections to maintain
        'max_overflow': 20,         # Allow up to 20 overflow connections
    }
    
    # Session configuration
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # Mail configuration - credentials must come from the environment
    MAIL_SERVER = os.environ.get('MAIL_SERVER', 'humisense.com')
    MAIL_PORT = int(os.environ.get('MAIL_PORT', 465))
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'True').lower() == 'true'
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME', '')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD', '')
    
    # Application settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max upload
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'uploads')

    # --- Humi (AI Business Concierge) -------------------------------------
    # One model, one call per turn. Everything is env-driven so the provider
    # can be swapped without touching code. No key means Humi degrades to a
    # human handoff rather than failing.
    LLM_PROVIDER = os.environ.get('LLM_PROVIDER', 'groq')
    LLM_API_KEY = os.environ.get('LLM_API_KEY', '')
    LLM_MODEL = os.environ.get('LLM_MODEL', 'llama-3.3-70b-versatile')
    LLM_BASE_URL = os.environ.get('LLM_BASE_URL', '')
    LLM_MAX_OUTPUT_TOKENS = int(os.environ.get('LLM_MAX_OUTPUT_TOKENS', 260))
    LLM_BRIEF_MAX_TOKENS = int(os.environ.get('LLM_BRIEF_MAX_TOKENS', 700))
    LLM_TEMPERATURE = float(os.environ.get('LLM_TEMPERATURE', 0.4))
    LLM_TIMEOUT = int(os.environ.get('LLM_TIMEOUT', 25))

    # Set HUMI_ENABLED=false to remove the widget without a code change.
    HUMI_ENABLED = os.environ.get('HUMI_ENABLED', 'true').lower() != 'false'


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    SQLALCHEMY_ECHO = False


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    SESSION_COOKIE_SECURE = True


class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'


config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}