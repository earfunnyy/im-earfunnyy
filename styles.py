terminal_css = """
html {
    background-color: #050505; /* Almost black */
    height: 100%;
}

body {
    background-color: #0d1117;
    color: #00ff41;
    font-family: 'Courier New', Courier, monospace;
    max-width: 800px;
    margin: 40px auto;
    padding: 20px;
    line-height: 1.6;
    border-radius: 15px;
    border: 1px solid #30363d;
    box-shadow: 0 0 20px rgba(0, 0, 0, 0.5);
}
a { color: #fff; text-decoration: underline; }
a:hover { background-color: #fff; color: #000; text-decoration: none; }
.prompt { color: #ff00ff; font-weight: bold; margin-right: 10px; }
.cursor { animation: blink 1s step-end infinite; }
@keyframes blink { 50% { opacity: 0; } }
hr { border: 1px dashed #30363d; margin: 20px 0; }

.copy-link {
    cursor: copy;
    color: #00ff41;
    text-decoration: none;
    border-bottom: 1px dashed #00ff41;
}
.copy-link:hover {
    background-color: #00ff41;
    color: #0d1117;
}
"""
