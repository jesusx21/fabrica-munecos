from api import FitnessMachineApp
from api.v1 import FitnessMachineAPI


def create_app(config):
    app = FitnessMachineApp(config)
    fitness_machine_api = FitnessMachineAPI(app)

    fitness_machine_api.install()

    return app
