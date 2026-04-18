from flask import Flask, request, render_template, session, redirect, jsonify
from utils import query
from utils.getHomeData import *
from utils.getComments_cData import *
from utils.getActor_tData import *
from utils.getRate_tData import *
from utils.getHotness import *
from utils.getCommentData import *
from utils.getType_tData import *
from utils.getLikes import *
from utils.getHotness_duibi import *
from utils.getHotness_yuyue import *
import re

app = Flask(__name__)
app.secret_key = 'This is secret_key you know ?'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    elif request.method == 'POST':
        request.form = dict(request.form)

    def filter_fn(item):
        return request.form['email'] in item

    users = query.querys('select * from user where email = %s', [request.form['email']], 'select')
    filter_list = list(filter(filter_fn, users))

    if len(filter_list):
        if request.form['password'] == filter_list[0][2]:
            session['email'] = request.form['email']
            session['role'] = 'user'
            return redirect('/home')
            # return render_template('error.html', message='登陆成功！')
        else:
            return render_template('error.html', message='密码错误！')
    else:
        return render_template('error.html', message='不存在该用户！')


# Admin login route
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'GET':
        return render_template('login.html')
    elif request.method == 'POST':
        request.form = dict(request.form)

    # Check if admin exists
    admin_email = request.form['email']
    admin_password = request.form['password']

    # For demo purposes, we'll hardcode the admin credentials
    # In a real application, you should store admin credentials in a database
    if admin_email == 'admin@example.com' and admin_password == 'admin123':
        session['email'] = admin_email
        session['role'] = 'admin'
        return redirect('/admin/dashboard')
    else:
        return render_template('error.html', message='管理员邮箱或密码错误！')


@app.route('/loginout')
def loginout():
    session.clear()
    return redirect('/login')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    elif request.method == 'POST':
        request.form = dict(request.form)
        if request.form['password'] != request.form['passwordChecked']:
            return render_template('error.html', message='两次密码不符合！')

    def filter_fn(item):
        return request.form['email'] in item

    users = query.querys('select * from user', [], 'select')
    filter_list = list(filter(filter_fn, users))

    if len(filter_list):
        return render_template('error.html', message='该用户已被注册！')
    else:
        query.querys('insert into user(email,password) values (%s,%s)',
                     [request.form['email'], request.form['password']])
        return redirect('/login')


@app.route('/home', methods=['GET', 'POST'])
def home():
    email = session.get('email')
    maxMovieLen, maxRate, maxCasts, maxHotness, maxTypes, maxComment = getHomeData()
    typeEcharData = getTypesEcharData()
    row, columns = getRateEcharData()

    return render_template(
        'index.html',
        email=email,
        maxMovieLen=maxMovieLen,
        maxRate=maxRate,
        maxCasts=maxCasts,
        maxHotness=maxHotness,
        maxTypes=maxTypes,
        maxComment=maxComment,
        typeEcharData=typeEcharData,
        row=row,
        columns=columns,
    )


# 预约热度
@app.route('/hotness_yuyue_t')
def hotness_yuyue_t():
    email = session.get('email')
    row, columns = getHotnessData_yuyueTop10()
    return render_template(
        'hotness_yuyue_t.html',
        email=email,
        row=row,
        columns=columns,
    )



# 热度top10
@app.route('/hotness_t')
def hotness_t():
    email = session.get('email')
    row, columns = getHotnessDataTop10()
    return render_template(
        'hotness_t.html',
        email=email,
        row=row,
        columns=columns,
    )


# 讨论数
@app.route('/comment_t')
def comment_t():
    email = session.get('email')
    rowCasts, columnsCasts = getCommentDataTop10()
    return render_template(
        'comment_t.html',
        email=email,
        rowCasts=rowCasts,
        columnsCasts=columnsCasts
    )


# 热度过万
@app.route('/likes_t')
def likes_t():
    email = session.get('email')
    rowCasts, columnsCasts = getLikesDataTop10()
    return render_template(
        'likes_t.html',
        email=email,
        rowCasts=rowCasts,
        columnsCasts=columnsCasts
    )


# 网剧和电视剧热度对比
@app.route('/hotness_duibi_t')
def hotness_duibi_t():
    email = session.get('email')
    wangju_data, dianshiju_data = getHotnessData_duibi()  # 假设这样返回数据
    row_wangju, columns_wangju = wangju_data
    row_dianshiju, columns_dianshiju = dianshiju_data

    # 将网剧和电视剧的数据都传递给模板
    return render_template(
        'hotness_duibi_t.html',
        email=email,
        wangju_titles=row_wangju,
        wangju_hotness=columns_wangju,
        dianshiju_titles=row_dianshiju,
        dianshiju_hotness=columns_dianshiju
    )


# 评分
@app.route('/rate_t/<type>', methods=['GET', 'POST'])
def rate_t(type):
    email = session.get('email')
    typeList = getAllTypes()
    row, columns = getAllRateDataByType(type)
    return render_template(
        'rate_t.html',
        email=email,
        typeList=typeList,
        type=type,
        row=row,
        columns=columns,
    )


# 三大类型
@app.route('/type_t')
def type_t():
    email = session.get('email')
    typesData_dianshiju = getTypeData_dianshiju()
    typesData_zoyi = getTypeData_zoyi()
    typesData_wangju = getTypeData_wangju()
    return render_template(
        'type_t.html',
        email=email,
        typesData_dianshiju=typesData_dianshiju,
        typesData_zoyi=typesData_zoyi,
        typesData_wangju=typesData_wangju,
    )


# 导演、演员
@app.route('/actor_t')
def actor_t():
    email = session.get('email')
    row, columns = getDirectorsDataTop20()
    rowCasts, columnsCasts = getCastsDataTop20()
    return render_template(
        'actor_t.html',
        email=email,
        row=row,
        columns=columns,
        rowCasts=rowCasts,
        columnsCasts=columnsCasts
    )


# 评论词云图
@app.route('/comments_c', methods=['GET', 'POST'])
def comments_c():
    email = session.get('email')
    if request.method == 'GET':
        return render_template('comments_c.html', email=email)
    else:
        resSrc, searchName = getCommentsImage(dict(request.form)['searchIpt'])
    return render_template('comments_c.html', email=email, resSrc=resSrc, searchName=searchName)


# 演员名词云图
@app.route('/casts_c', methods=['GET', 'POST'])
def casts_c():
    email = session.get('email')
    return render_template('casts_c.html', email=email)


@app.route('/')
def allRequest():
    return redirect('/login')


# Admin dashboard route
@app.route('/admin/dashboard')
def admin_dashboard():
    if session.get('role') != 'admin':
        return redirect('/login')
    email = session.get('email')
    # Get system overview data
    maxMovieLen, maxRate, maxCasts, maxHotness, maxTypes, maxComment = getHomeData()
    return render_template(
        'admin/dashboard.html',
        email=email,
        maxMovieLen=maxMovieLen,
        maxRate=maxRate,
        maxCasts=maxCasts,
        maxHotness=maxHotness,
        maxTypes=maxTypes,
        maxComment=maxComment,
    )


# Admin data management route
@app.route('/admin/data-management')
def admin_data_management():
    if session.get('role') != 'admin':
        return redirect('/login')
    email = session.get('email')
    return render_template('admin/data-management.html', email=email)


# Admin user management route
@app.route('/admin/user-management')
def admin_user_management():
    if session.get('role') != 'admin':
        return redirect('/login')
    email = session.get('email')
    # Get all users
    users = query.querys('select * from user', [], 'select')
    return render_template('admin/user-management.html', email=email, users=users)


# Admin statistics route
@app.route('/admin/statistics')
def admin_statistics():
    if session.get('role') != 'admin':
        return redirect('/login')
    email = session.get('email')
    # Get statistics data
    maxMovieLen, maxRate, maxCasts, maxHotness, maxTypes, maxComment = getHomeData()
    typeEcharData = getTypesEcharData()
    row, columns = getRateEcharData()
    return render_template(
        'admin/statistics.html',
        email=email,
        maxMovieLen=maxMovieLen,
        maxRate=maxRate,
        maxCasts=maxCasts,
        maxHotness=maxHotness,
        maxTypes=maxTypes,
        maxComment=maxComment,
        typeEcharData=typeEcharData,
        row=row,
        columns=columns,
    )


# Admin settings route
@app.route('/admin/settings')
def admin_settings():
    if session.get('role') != 'admin':
        return redirect('/login')
    email = session.get('email')
    return render_template('admin/settings.html', email=email)


# Admin profile route
@app.route('/admin/profile')
def admin_profile():
    if session.get('role') != 'admin':
        return redirect('/login')
    email = session.get('email')
    return render_template('admin/profile.html', email=email)


# 定义了一个 Flask 应用的全局前置请求处理器（before request handler）
# 它会在每次请求到达 Flask 应用之前运行
@app.before_request
def before_requre():
    # 定义一个正则表达式模式，匹配以 '/static' 开头的路径
    pat = re.compile(r'^/static')

    # 如果请求的路径匹配 '/static' 开头，则不进行后续的检查，直接返回
    # 这意味着静态文件的请求不会被后续的认证逻辑所拦截
    if re.search(pat, request.path):
        return

    # 如果请求的路径是 "/login"，同样不进行后续的检查，直接返回
    # 这允许用户直接访问登录页面，而不需要先登录
    if request.path == "/login":
        return

    # 如果请求的路径是 '/admin/login'，同样不进行后续的检查，直接返回
    if request.path == '/admin/login':
        return

    # 如果请求的路径是 '/register'，同样不进行后续的检查，直接返回
    # 假设 '/register' 是注册页面的路径，允许用户直接访问注册页面
    if request.path == '/register':
        return

    # 尝试从 session 中获取用户的电子邮件地址
    email = session.get('email')

    # 如果 session 中存在电子邮件地址（即用户已登录）
    if email:
        # 则不进行任何操作，返回 None 表示继续处理该请求
        return None

    # 如果 session 中不存在电子邮件地址（即用户未登录）
    # 则重定向用户到登录页面 '/login'
    return redirect('/login')


if __name__ == '__main__':
    app.run()
