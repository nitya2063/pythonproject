from flask import render_template, url_for,redirect,session, make_response,request,flash
from blog import app
from blog.forms import LoginForm


@app.route("/")
def home():
  #email=request.cookies.get('email')
  email= session.get('email')
  return render_template('home.html',email=email)

@app.route("/nitya")
def nitya():
    return render_template('nitya.html')

from blog import appfrom blog.forms import LoginForm, UploadForm

@app.route("/", methods=["GET","POST"])
def home():
    form=UploadForm()

    if form.validate_on_submit():
        Uploaded_file=form.file.data
        filename=secure_filename(uploaded_file.filename)
        filepath=os.path.join("blog/static/",filename)

        uploaded_file.save(filepath)
        flash("File saved" "success")
        return f"Saved to {filepath}"
    email=swession.get('email')
    return render_template('home.html', email=email, form=form)

@app.route("/login", methods=["GET","POST"])
def login():
    form= LoginForm()
    if form.validate_on_submit():
       # resp= make_response(redirect(url_for("home")))
        #resp.set_cookie('email',form.email.data)
        #return resp
        flash('vayoo babuuuu', 'success')
        session["email"]=form.email.data
        return redirect(url_for("home"))
    else:
        flash("Invalid message")
    return render_template('login.html', form=form)    
