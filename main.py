#Импорт
from flask import Flask, render_template,request, redirect
import os


app = Flask(__name__)

#Запуск страницы с контентом



#Динамичные скиллы
@app.route('/', methods=['GET', 'POST'])
def index():
    button_python = False
    button_tg = False
    button_html = False
    button_db = False
    if request.method == 'POST':
        button_python = request.form.get('button_python')
        button_tg = request.form.get('button_tg')
        button_html = request.form.get('button_html')
    return render_template(
        'index.html',
        button_python=button_python,
        button_tg=button_tg,
        button_html=button_html,
    )

#if __name__ == "__main__":
#    app.run(debug=True)
if __name__=="__main__":
    app.run(host=os.getenv('IP', '0.0.0.0'), 
            port=int(os.getenv('PORT', 4444)))