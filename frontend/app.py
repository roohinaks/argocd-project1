from flask import Flask,render_template
import os
import requests

BACKEND_URL=os.environ.get('BACKEND_URL', 'http://localhost:8000')
app=Flask('__name__')

PORT = os.environ.get('PORT', 9000)
@app.route('/')
def index():
    env = dict(os.environ)
    response=requests.get(f'{BACKEND_URL}/api/get')
    data = response.json()
    
    return render_template('demo.html', env=env, data=data['data'])

if __name__ == '__main__':
    app.run(debug=True, port=PORT, host='0.0.0.0')    