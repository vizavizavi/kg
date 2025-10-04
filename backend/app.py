from flask import Flask, request, jsonify, send_from_directory, render_template
from werkzeug.utils import secure_filename
import os
import cv2
import numpy as np
from scipy.signal import savgol_filter
import matplotlib.pyplot as plt
from flask_cors import CORS

# Указываем, что Flask будет обслуживать шаблоны и статику из frontend/
app = Flask(__name__, template_folder='../frontend', static_folder='../frontend/static')
CORS(app)

UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

from utils import compress_video, compute_diff_video, compute_error_graph, find_max_error_frame

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_video():
    try:
        print("Received request")
        if 'file' not in request.files:
            print("No 'file' in request.files")
            return jsonify({'error': 'No file part'}), 400
        file = request.files['file']
        print(f"File name: {file.filename}")
        if file.filename == '':
            print("Empty filename")
            return jsonify({'error': 'No selected file'}), 4