from config import Config
from create_app import create_app

config = Config('config.ini')
app = create_app(config)
