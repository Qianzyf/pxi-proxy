import requests
from flask import Flask, jsonify

app = Flask(__name__)

PID_API = 'https://www.pixiv.net/ajax/illust/'
UID_API = 'https://www.pixiv.net/ajax/user/'
HEADER = {
    'Referer': 'https://www.pixiv.net'
}

@app.route('/<pid>')
def get_illust(pid):
    url = PID_API + pid + '/pages?lang=zh'
    resp = requests.get(url, headers=HEADER)

    list = resp.json()['body']
    if len(list) == 0:
        return jsonify(
            {
                'status': 'error',
                'url_list': 'No Found...'
            }
        ), 200
    
    url_list = []
    for item in list:
        url_list.append(item['urls']['original'])

    data = {'status': 'ok', 'url_list': url_list}
    return jsonify(data), 200

@app.route('/u/<uid>')
def get_user_all(uid):
    url = UID_API + uid + '/profile/all?lang=zh'
    resp = requests.get(url, headers=HEADER)
    illusts = list(resp.json()['body']['illusts'].keys())
    
    return jsonify(
        {
            'status': 'ok',
            'illusts': list(illusts),
        }
    )