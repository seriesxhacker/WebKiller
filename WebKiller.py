import http.server
import socketserver
import threading
import webbrowser
import secrets
import string
import time
from urllib.parse import urlparse, parse_qs

PORT = 8080

banner = r'''
__      __   _     _  ___ _ _            
\ \    / /__| |__ | |/ (_) | | ___ _ __
 \ \/\ / / _ \ '_ \| ' /| | | |/ _ \ '__|
  \ V  V /  __/ |_) | . \| | | |  __/ |   
   \_/\_/ \___|_.__/|_|\_\_|_|_|\___|_|  
'''

alphabet = string.ascii_uppercase + string.digits
session_key = '-'.join(
    ''.join(secrets.choice(alphabet) for _ in range(4))
    for _ in range(4)
)

print(banner)
print('[+] Initializing engine...')
time.sleep(0.6)
print('[+] Loading modules...')
time.sleep(0.6)

cmd = input('(1wsk)> ')

print('\n[+] Parsing command...')
time.sleep(0.7)
print('[+] Session key generated successfully')
time.sleep(0.7)
print(f'[+] ACCESS KEY: {session_key}')
time.sleep(0.7)
print('[+] Preparing interface...')
time.sleep(0.7)
print(f'[+] Local interface ready at http://127.0.0.1:{PORT}')
time.sleep(0.7)

HTML = f'''
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>WebKiller</title>
<style>
body {{
    margin:0;
    background:black;
    color:#00ff00;
    font-family:monospace;
    overflow:hidden;
}}

#overlay {{
    position:absolute;
    width:100%;
    height:100%;
    background:black;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    text-align:center;
}}

h1 {{
    font-size:48px;
    margin-bottom:20px;
}}

p {{
    width:70%;
    line-height:1.7;
    font-size:18px;
}}

input {{
    margin-top:20px;
    padding:14px;
    width:300px;
    background:black;
    color:#00ff00;
    border:2px solid #00ff00;
    font-size:18px;
}}

button {{
    padding:14px 20px;
    margin-left:10px;
    background:#00ff00;
    border:none;
    color:black;
    font-weight:bold;
    cursor:pointer;
}}

#footer {{
    position:absolute;
    bottom:15px;
    font-size:14px;
}}

#logs {{
    position:absolute;
    top:20px;
    left:20px;
    text-align:left;
    font-size:14px;
    opacity:0.8;
}}
</style>
</head>
<body>

<div id="logs"></div>

<div id="overlay">
    <h1>THIS WEBSITE HAS BEEN HACKED</h1>

    <p>
        upgrade your dump protection lazy developer.<br>Dear website owner, all files on this site have been encrypted. You must pay a ransom to restore your site to its previous state. The files have not yet been deleted, but they are encrypted and cannot be accessed without entering the password. Email: seriesxhacker1@gmail.com<br><br>
        Enter access key to restore your fuckin ass website.
    </p>

    <div>
        <input id="pass" placeholder="ACCESS KEY">
        <button onclick="unlock()">UNLOCK</button>
    </div>

    <div id="footer">
        by seriesx using WebKiller
    </div>
</div>

<script>
const logs = [
    '[+] Establishing secure session...',
    '[+] Checking integrity...',
    '[+] Loading recovery environment...',
    '[+] Session monitoring enabled...',
    '[+] Awaiting access key...'
];

let i = 0;
setInterval(() => {{
    if(i < logs.length) {{
        document.getElementById('logs').innerHTML += logs[i] + '<br>';
        i++;
    }}
}}, 900);

function unlock() {{
    const val = document.getElementById('pass').value;

    if(val === '{session_key}') {{
        document.body.innerHTML = `
        <div style="
            background:black;
            color:#00ff00;
            width:100vw;
            height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
            font-family:monospace;
            font-size:40px;
        ">
            ACCESS GRANTED
        </div>`;
    }}
}}
</script>

</body>
</html>
'''

target_url = cmd.split()[-1] if 'http' in cmd else 'https://example.com'

HTML = HTML.replace('</body>', f'''
<script>
setTimeout(() => {{
    const frame = document.createElement('iframe');
    frame.src = "{target_url}";
    frame.style.position = 'absolute';
    frame.style.top = '0';
    frame.style.left = '0';
    frame.style.width = '100%';
    frame.style.height = '100%';
    frame.style.border = 'none';
    frame.style.zIndex = '-1';
    document.body.appendChild(frame);
}}, 1000);

function unlock() {{
    const val = document.getElementById('pass').value;

    if(val === '{session_key}') {{
        document.body.innerHTML = `
        <div style="
            background:black;
            color:#00ff00;
            width:100vw;
            height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
            font-family:monospace;
            font-size:48px;
        ">
            ACCESS GRANTED
        </div>`;

        setTimeout(() => {{
            window.location.href = '{target_url}';
        }}, 3000);
    }}
}}
</script>
</body>
''')

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(HTML.encode())

server = socketserver.TCPServer(("", PORT), Handler)

thread = threading.Thread(target=server.serve_forever)
thread.daemon = True
thread.start()

while True:
    time.sleep(1)