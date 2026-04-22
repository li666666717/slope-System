from flask import Flask, render_template, request
import numpy as np

# 模拟模型
class DummyModel:
    def predict(self, X):
        height, angle, c, phi, density, rainfall, displacement, support, water, soil_type, disturb, struct = X[0]
        score = displacement * 0.5 + rainfall * 0.3 + (1-support)*20
        if score < 20:
            return [0]
        elif score < 50:
            return [1]
        elif score < 100:
            return [2]
        else:
            return [3]

app = Flask(__name__)
model = DummyModel()

# ====================== 修复在这里 ======================
# 1. 首页 = 地图页面（index.html）
@app.route('/')
def index():
    return render_template('index.html')

# 2. 评估系统页面（边坡工程风险智能评估系统.html）
@app.route('/边坡工程风险智能评估系统.html')
def assessment():
    return render_template('边坡工程风险智能评估系统.html', result="", result_color="", advice="")

# 3. 评估接口
@app.route('/predict', methods=['POST'])
def predict():
    height = float(request.form['height'])
    angle = float(request.form['angle'])
    cohesion = float(request.form['cohesion'])
    friction = float(request.form['friction'])
    density = float(request.form['density'])
    rainfall = float(request.form['rainfall'])
    displacement = float(request.form['displacement'])
    support = int(request.form['support'])
    water_level = float(request.form['water_level'])
    rock_soil_type = int(request.form['rock_soil_type'])
    disturbance = int(request.form['disturbance'])
    structure = int(request.form['structure'])

    features = np.array([[height, angle, cohesion, friction, density, rainfall, displacement, support, water_level, rock_soil_type, disturbance, structure]])
    risk_level = model.predict(features)[0]

    if risk_level == 0:
        result = "低风险"
        result_color = "#2e7d32"
        advice = "边坡稳定，常规监测即可。"
    elif risk_level == 1:
        result = "中风险"
        result_color = "#f57c00"
        advice = "加强巡查，关注降雨与位移。"
    elif risk_level == 2:
        result = "高风险"
        result_color = "#d32f2f"
        advice = "立即预警，暂停施工，检查支护。"
    else:
        result = "极高风险"
        result_color = "#b71c1c"
        advice = "立即撤离！启动应急预案！"

    return render_template('边坡工程风险智能评估系统.html',
        result=f"当前边坡状态：{result}",
        result_color=result_color,
        advice=advice)

if __name__ == '__main__':
    app.run()
  