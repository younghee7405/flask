from flask import Flask ,  render_template # Flask 클래스 임포트

app = Flask(__name__) # 애플리케이션 객체 생성

@app.route('/')  #라우팅(경로 설정)
def home():  # 뷰 함수 정의
    return render_template('index.html', title="나의 홈페이지", user_name="신영희")

@app.route('/flower')
def flower_shop():
    # 꽃가게 홍보 페이지를 보여줍니다.
    return render_template('flower.html')

# def hello():  # 뷰 함수 정의
#     return '<h1>안녕 내 홈페이지에 온걸환경해!!</h1>'  # 간단한 HTML 반환

if __name__ == '__main__':  # 메인 모듈로 실행될 때
    app.run(debug=True)  # 디버그 모드로 애플리케이션 실행


