"""Sample app for the observability demo.

Exposes Prometheus metrics on /metrics, a /health endpoint, and a
/fail switch used by scripts/simulate-incident.sh to drive the error
rate up so alerts can be observed firing. No real business logic.
"""
import os
import random
import time

from flask import Flask, jsonify, request
from prometheus_client import Counter, Histogram, generate_latest

app = Flask(__name__)

REQUESTS = Counter(
    "http_requests_total", "Total HTTP requests", ["method", "status"]
)
LATENCY = Histogram(
    "http_request_duration_seconds", "Request latency in seconds"
)

failure_mode = os.environ.get("FAILURE_MODE", "off") == "on"


@app.before_request
def _start_timer():
    request.started = time.time()


@app.after_request
def _record(response):
    LATENCY.observe(time.time() - request.started)
    REQUESTS.labels(method=request.method, status=response.status_code).inc()
    return response


@app.route("/")
def index():
    if failure_mode and random.random() < 0.6:
        return jsonify(error="simulated failure"), 500
    return jsonify(service="observability-sample-app", status="ok")


@app.route("/health")
def health():
    return jsonify(status="healthy"), 200


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": "text/plain"}


@app.route("/fail", methods=["POST"])
def fail():
    global failure_mode
    failure_mode = True
    return jsonify(failure_mode="on"), 200


@app.route("/recover", methods=["POST"])
def recover():
    global failure_mode
    failure_mode = False
    return jsonify(failure_mode="off"), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
