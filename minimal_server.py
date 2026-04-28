"""
Simple standalone Flask server - NO imports from other modules
"""
from flask import Flask, render_template

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Server is Working!</title>
        <style>
            body { 
                font-family: Arial, sans-serif; 
                display: flex; 
                justify-content: center; 
                align-items: center; 
                height: 100vh; 
                margin: 0;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }
            .container {
                background: white;
                padding: 40px;
                border-radius: 10px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.3);
                text-align: center;
            }
            h1 { color: #667eea; }
            .status { 
                color: #27ae60; 
                font-size: 24px; 
                margin: 20px 0;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>✅ Flask Server is Running!</h1>
            <div class="status">🚀 Port 5000 is working correctly</div>
            <p>The server is responding to requests.</p>
            <p><strong>Next step:</strong> Your main application database and routes need to load.</p>
        </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
    print("\n" + "=" * 70)
    print("MINIMAL TEST SERVER")
    print("=" * 70)
    print("\n🌐 Starting on http://0.0.0.0:5000")
    print("📍 Keep this window open!")
    print("\n" + "=" * 70 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
