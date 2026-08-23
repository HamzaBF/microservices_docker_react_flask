import os


class Config:
    """Base config"""
    # DEBUG = False
    TESTING = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class DevelopmentConfig(Config):
    """Development config"""
    DEBUG = True
    TESTING = False
    # SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')


class TestingConfig(Config):
    """Testing config"""
    DEBUG = True
    TESTING = True
    # SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_TEST_URL')


class ProductionConfig(Config):
    """Production config"""
    DEBUG = False
    TESTING = False
    # SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')
