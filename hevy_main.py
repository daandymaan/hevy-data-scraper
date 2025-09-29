from flask import Flask, request

import hevy_automation

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    print(request.json)
    hevy_automation.start_script()
    return 'success', 200

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
