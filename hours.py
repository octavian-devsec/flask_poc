"""Main app module initializer."""

from flask import Flask, request, abort
from utilities import ScheduleSchema, translate, BAD_REQUEST


def create_app():
    """Create and configure the app."""
    app = Flask(__name__)
    app.config.from_object("config")

    @app.route("/hours", methods=["POST"])
    def hours():
        """Translate input payload into human-readable format http response."""
        validation_schema = ScheduleSchema()
        input_data = request.get_json()
        errors = validation_schema.validate(input_data)
        if errors:
            abort(BAD_REQUEST, str(errors))

        result_data = translate(input_data)
        return result_data

    return app


if __name__ == "__main__":
    application = create_app()
    application.run()
