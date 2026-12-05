import os
import threading
from datetime import datetime, timezone

from flask import Flask, jsonify, request


app = Flask(__name__)

# Controlled simulation state.
# This service never modifies the host machine.
SIMULATION_STATE = {
    "failed": False
}

STATE_LOCK = threading.Lock()


def verify_authorization():
    """Allow control operations only with the configured secret."""

    expected_token = os.environ.get("CLOUD_SERVICE_TOKEN")

    if not expected_token:
        return False

    authorization = request.headers.get("Authorization", "")
    return authorization == f"Bearer {expected_token}"


def current_status():
    with STATE_LOCK:
        failed = SIMULATION_STATE["failed"]

    return {
        "service": "SENTINEL-X Cloud Test Service",
        "status": "UNHEALTHY" if failed else "HEALTHY",
        "simulated_failure": failed,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "service": "SENTINEL-X Cloud Test Service",
        "message": "Cloud test service is running.",
        "health_endpoint": "/health"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    """Public, read-only health endpoint."""

    result = current_status()

    if result["simulated_failure"]:
        return jsonify(result), 503

    return jsonify(result), 200


@app.route("/simulate-failure", methods=["POST"])
def simulate_failure():
    """Activate a controlled failure in this test service only."""

    if not verify_authorization():
        return jsonify({
            "error": "Unauthorized. Valid authorization is required."
        }), 401

    with STATE_LOCK:
        SIMULATION_STATE["failed"] = True

    return jsonify({
        "message": "Controlled simulated failure activated.",
        **current_status()
    }), 200


@app.route("/recover", methods=["POST"])
def recover():
    """Reset only the test service's simulated failure state."""

    if not verify_authorization():
        return jsonify({
            "error": "Unauthorized. Valid authorization is required."
        }), 401

    with STATE_LOCK:
        SIMULATION_STATE["failed"] = False

    result = current_status()

    return jsonify({
        "message": "Simulated recovery completed.",
        **result
    }), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )