from flask import Flask, send_from_directory, Response
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

SAMPLES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples")

INDEX_HTML = """<!doctype html>
<html>python -m pip show flask-cors
python -m pip show flask
python -m pip list

<head>.py

<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Web Piano</title>
<style>
body { font-family: sans-serif; display:flex; flex-direction:column; align-items:center; gap:16px; padding:20px; background:#fafafa; }
.keys { display:flex; gap:10px; }
.key { width:64px; height:180px; display:flex; align-items:flex-end; justify-content:center; border-radius:8px; background:linear-gradient(#fff,#e8e8e8); box-shadow:0 6px 14px rgba(0,0,0,0.08); padding-bottom:10px; cursor:pointer; user-select:none; }
.label { font-weight:700; font-size:16px; }
.note { font-size:12px; color:#333; }
</style>
</head>
<body>
<h2>Web Piano</h2>
<div class="keys" id="keys"></div>
<script>
const KEY_TO_NOTE={z:60,x:62,c:64,v:65,b:67,n:69,m:71,",":72};
const samples={};
const keys=document.getElementById("keys");

Object.entries(KEY_TO_NOTE).forEach(([k,n])=>{
  const a=new Audio("/samples/"+n+".wav");
  a.preload="auto";
  samples[n]=a;
  const d=document.createElement("div");
  d.className="key";
  d.dataset.note=n;
  d.innerHTML=`<div style='text-align:center'><div class='label'>${k.toUpperCase()}</div><div class='note'>${n}</div></div>`;
  d.onclick=()=>play(n);
  keys.appendChild(d);
});

function play(n){
  const a=samples[n];
  if(!a)return;
  const c=a.cloneNode();
  c.play();
  flash(n);
}

function flash(n){
  const btn=[...document.querySelectorAll(".key")].find(e=>e.dataset.note==n);
  if(!btn)return;
  btn.style.boxShadow="0 4px 12px rgba(0,0,0,0.3)";
  setTimeout(()=>btn.style.boxShadow="",120);
}

window.onkeydown=e=>{
  if(e.repeat)return;
  const k=e.key.toLowerCase();
  if(k in KEY_TO_NOTE)play(KEY_TO_NOTE[k]);
};
</script>
</body>
</html>"""

@app.route("/")
def index():
    return Response(INDEX_HTML, mimetype="text/html")

@app.route("/samples/<path:filename>")
def serve_sample(filename):
    return send_from_directory(SAMPLES_DIR, filename)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
