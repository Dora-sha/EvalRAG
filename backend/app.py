import os
import json
from flask_cors import CORS
from flask import Flask, request, jsonify
import numpy as np
import pandas as pd

from alg.dataService import DataService

app = Flask(__name__)

CORS(app)

UPLOAD_FOLDER = './static/images'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'JPEG'}

FILE_ABS_PATH = os.path.dirname(__file__)
ROOT_PATH = os.path.abspath(os.path.join(FILE_ABS_PATH, '..'))
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


def allowed_file(filename):
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


dm = DataService()

def convert(obj):
    if isinstance(obj, np.float32):
        return float(obj)
    elif isinstance(obj, np.int32):
        return int(obj)
    elif isinstance(obj, dict):
        return {k: convert(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert(i) for i in obj]
    return obj

@app.route('/get_data_names', methods=['POST'])
def get_data_names():
    data_names = dm.get_data_names()
    return {"dataSetOptions": data_names}


@app.route('/get_model_names', methods=['POST'])
def get_model_names():
    data = request.json
    model_names = dm.get_model_names(data_name=data["dataName"])
    return {"modelOptions": model_names}


if __name__ == '__main__':
    # dm.load_init()
    app.run(host="0.0.0.0", port=8787, debug=True)
