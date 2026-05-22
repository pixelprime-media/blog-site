from flask import (
    Flask,
    render_template,
    redirect,
    request,
    url_for
)

from flask_sqlalchemy import SQLAlchemy

from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from flask_admin.theme import Bootstrap4Theme

from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    logout_user,
    login_required,
    current_user
)

# ==========================================
# App Setup
# ==========================================

app = Flask(__name__)

app.config['SECRET_KEY'] = 'change-this-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///studio.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ==========================================
# Database Setup
# ==========================================

db = SQLAlchemy(app)

# ==========================================
# Login Manager Setup
# ==========================================

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = 'login'

# ==========================================
# Admin Panel Setup
# ==========================================

admin = Admin(
    app,
    name='Studio Admin',
    theme=Bootstrap4Theme()
)

# ==========================================
# Database Models
# ==========================================

class User(UserMixin, db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(200),
        nullable=False
    )


class Project(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(
        db.String(200),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    image = db.Column(db.String(300))


class Actor(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        nullable=False
    )

    bio = db.Column(db.Text)

    image = db.Column(db.String(300))


class BlogPost(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(
        db.String(200),
        nullable=False
    )

    content = db.Column(db.Text)

# ==========================================
# Flask Login User Loader
# ==========================================

@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))

# ==========================================
# Secure Admin View
# ==========================================

class SecureModelView(ModelView):

    def is_accessible(self):

        return current_user.is_authenticated

    def inaccessible_callback(self, name, **kwargs):

        return redirect(url_for('login'))

# ==========================================
# Register Admin Views
# ==========================================

admin.add_view(SecureModelView(Project, db))
admin.add_view(SecureModelView(Actor, db))
admin.add_view(SecureModelView(BlogPost, db))
admin.add_view(SecureModelView(User, db))

# ==========================================
# Authentication Routes
# ==========================================

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']

        password = request.form['password']

        user = User.query.filter_by(
            username=username,
            password=password
        ).first()

        if user:

            login_user(user)

            return redirect('/admin')

    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():

    logout_user()

    return redirect('/')

# ==========================================
# Website Routes
# ==========================================

@app.route('/')
def home():

    projects = Project.query.all()

    actors = Actor.query.all()

    return render_template(
        'index.html',
        projects=projects,
        actors=actors
    )


@app.route('/projects')
def projects_page():

    projects = Project.query.all()

    return render_template(
        'projects.html',
        projects=projects
    )


@app.route('/project/<int:id>')
def project_detail(id):

    project = Project.query.get_or_404(id)

    return render_template(
        'project_detail.html',
        project=project
    )


@app.route('/actors')
def actors_page():

    actors = Actor.query.all()

    return render_template(
        'actors.html',
        actors=actors
    )


@app.route('/actor/<int:id>')
def actor_detail(id):

    actor = Actor.query.get_or_404(id)

    return render_template(
        'actor_detail.html',
        actor=actor
    )


@app.route('/blog')
def blog():

    posts = BlogPost.query.all()

    return render_template(
        'blog.html',
        posts=posts
    )


@app.route('/post/<int:id>')
def post_detail(id):

    post = BlogPost.query.get_or_404(id)

    return render_template(
        'post_detail.html',
        post=post
    )

# ==========================================
# Run App
# ==========================================

if __name__ == '__main__':

    with app.app_context():

        db.create_all()
    #app.run(debug=True)
    app.run(host='0.0.0.0', port=5000)