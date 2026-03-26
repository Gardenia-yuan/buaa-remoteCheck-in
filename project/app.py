from flask import Flask, request, jsonify
import sign
import check
import os

app = Flask(__name__)

# 首页
@app.route('/')
def index():
    return open('index.html', encoding='utf-8').read()

# 签到接口
@app.route('/sign', methods=['POST'])
def do_sign():
    student_id = request.form.get('student_id')
    result = sign.sign(student_id)
    return jsonify({"msg": result})

# 查询接口
@app.route('/check', methods=['POST'])
def do_check():
    student_id = request.form.get('student_id')
    result = check.check_sign_status(student_id)
    return jsonify(result)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
