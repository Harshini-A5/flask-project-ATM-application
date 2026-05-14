from flask import Flask,request,redirect,url_for,render_template,make_response
from datetime import datetime
app=Flask(__name__)#api instance
userdata={}#used to store data
statements={}#used to store statements data
@app.route('/')
def index():
    return render_template('welcome.html')
@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        username=request.form['username'] # gets the client
        useremail=request.form['useremail']
        userpassword=request.form['userpassword']
        userpin_no=request.form['userpin_no']
        if username not in userdata:
            userdata[username]={'userEmail':useremail,
            'userpassword':userpassword,'userpin_no':userpin_no,'Amount':0}
            if username not in statements:
                statements[username]={'deposite_sts':[],'withdraw_sts':[]}
            # return userdata
            return redirect(url_for('login'))
        else:
            return 'user name already exists.'
    return render_template('register.html')
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        login_username=request.form['username']
        login_password=request.form['userpassword']
        login_userpinno=request.form['userpinno']
        if login_username in userdata:#check user exists in userdata
            stored_password=userdata[login_username]['userpassword']
            if login_password==stored_password:
                stored_pinno=userdata[login_username]['userpin_no']
                if stored_pinno==login_userpinno:
                    #creating cookie for user identification temporaary info about user
                    # return 'dashboard'
                    # return redirect(url_for('dashboard'))
                    #creating cookie for user identification temporary information about user
                    resp=make_response(redirect(url_for('dashboard')))
                    resp.set_cookie('UserId',login_username)
                    return resp
                else:
                    return 'user pinno is wrong...❌'
            else:
                return 'user password is wrong...❌'
        else:
            return 'user name is wrong....❌'
    return render_template('login.html')
@app.route('/dashboard',methods=['GET','POST'])
def dashboard():
    if request.cookies.get('UserId'):
        return render_template('dashboard.html')
    else:
        return 'pls login to access dash board.'
@app.route('/deposite',methods=['GET','POST'])
def deposite():
    if request.cookies.get('UserId'):
        username=request.cookies.get('UserId')
        if request.method=='POST':
            Deposite_Amount=int(request.form['Deposite_Amount'])
            balance_amount=userdata[username]['Amount']
            if Deposite_Amount>0:
                if Deposite_Amount%100==0:
                    if Deposite_Amount<=50000:
                        userdata[username]['Amount']=balance_amount+Deposite_Amount
                        deposite_time=datetime.now()#generates current time
                        deposite_data=(Deposite_Amount,deposite_time)
                        statements[username]['deposite_sts'].append(deposite_data)
                        # return userdata
                        return redirect(url_for('userbalance'))
                    else:
                        return 'Amount should e less <= 50000'
                else: 
                    return 'Amount should be multiple of 100'
            else: 
                return 'Amount should be>0'
        return render_template('deposite.html')    
        
    else:
        return 'Please login to access  dashboard features.'
@app.route('/withdraw',methods=['GET','POST'])
def withdraw():
    if request.cookies.get('UserId'):
        username=request.cookies.get('UserId')
        if request.method=='POST':
            withdraw_Amount=int(request.form['withdraw_Amount'])
            balance_amount=userdata[username]['Amount']
            if withdraw_Amount>0:
                if withdraw_Amount%100==0:
                    if withdraw_Amount<=balance_amount:
                        userdata[username]['Amount']=balance_amount-withdraw_Amount
                        withdraw_time=datetime.now()#generates current time
                        withdraw_data=(withdraw_Amount,withdraw_time)
                        statements[username]['deposite_sts'].append(withdraw_data)
                        # return userdata
                        return redirect(url_for('userbalance'))
                    else:
                        return 'Amount should e less <= 50000'
                else: 
                    return 'Amount should be multiple of 100'
            else: 
                return 'Amount should be>0'
        return render_template('withdraw.html')    
    else:
        return 'Please login to access  dashboard features.'
@app.route('/userstatements')
def userstatements():
    if request.cookies.get('UserId'):
        username=request.cookies.get('UserId')
        user_depositestatements=statements[username]['deposite_sts']#returns list of deposite_sts
        user_withdrawstatements=statements[username]['withdraw_sts']#returns list of withdraw_sts
        return render_template('statements.html',user_depositestatements=user_depositestatements,user_withdrawstatements=user_withdrawstatements)
    else:
        return 'pls login to access dathboard features'
@app.route('/userbalance')
def userbalance():
    if request.cookies.get('UserId'):
        username=request.cookies.get('UserId')
        user_balanceamount=userdata[username]['Amount']
        # return render_template('balance.html')
        return render_template('balance.html',user_balanceamount=user_balanceamount)
    else:
        return 'pls login to access dashboard features'
@app.route('/logout')
def logout():
    if request.cookies.get('UserId'):
        resp=make=make_response(redirect(url_for('login')))
        resp.delete_cookie('UserId')
        return resp
    else:
        return 'pls login to logout'
app.run(use_reloader=True,debug=True)