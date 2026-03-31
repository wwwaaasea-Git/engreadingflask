from flask import Flask, render_template

app = Flask(__name__)

# 首頁路由：英文教材互動練習器
@app.route('/')
def index():
    return render_template('index.html')

# 測驗頁面路由：綜合練習測驗
@app.route('/test')
def test():
    return render_template('test.html')

if __name__ == '__main__':
    # debug=True 可以在你修改程式碼後自動重新載入伺服器
    app.run(debug=True, port=5000)