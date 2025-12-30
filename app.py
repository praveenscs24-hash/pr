from flask import Flask, request, jsonify
from flask_cors import CORS
import database
from ai_model import predict_disease


app = Flask(__name__)
CORS(app)


@app.route('/consult', methods=['POST'])
def consult():
data = request.json
name = data['name']
age = data['age']
symptoms = data['symptoms']


diagnosis = predict_disease(symptoms)


database.cursor.execute(
"INSERT INTO patients (name, age, symptoms, diagnosis) VALUES (?, ?, ?, ?)",
(name, age, symptoms, diagnosis)
)
database.conn.commit()


return jsonify({
'diagnosis': diagnosis
})


if __name__ == '__main__':
app.run(debug=True)