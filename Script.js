function consultDoctor() {
const name = document.getElementById('name').value;
const age = document.getElementById('age').value;
const symptoms = document.getElementById('symptoms').value;


fetch('http://127.0.0.1:5000/consult', {
method: 'POST',
headers: { 'Content-Type': 'application/json' },
body: JSON.stringify({ name, age, symptoms })
})
.then(res => res.json())
.then(data => {
document.getElementById('result').innerText = data.diagnosis;
});
}