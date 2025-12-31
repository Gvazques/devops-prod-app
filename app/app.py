from flask import Flask
import mysql.connector
import logging

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
)


@app.route("/")
def home():
	logging.info("Home endpoint was called")
	return "Production DevOps App is Running"

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=int(__import__('os').environ.get("APP_PORT", 5000)))
