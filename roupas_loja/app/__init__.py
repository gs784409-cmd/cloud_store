from flask import Flask, render_template, request, redirect, url_for, flash, session
from .config import Config
from .models import db, User, Product

def create_app():
    app = Flask(__name__, template_folder='../templates', static_folder='../static')
    app.config.from_object(Config)
    
    db.init_app(app)
    
    # Routes
    @app.route('/')
    def index():
        if 'user_id' not in session:
            return redirect(url_for('login'))
        products = Product.query.all()
        return render_template('index.html', products=products)

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']
            user = User.query.filter_by(username=username).first()
            if user and user.check_password(password):
                session['user_id'] = user.id
                return redirect(url_for('index'))
            flash('Invalid username or password')
        return render_template('login.html')

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form['username']
            email = request.form['email']
            password = request.form['password']
            user = User(username=username, email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            flash('Registration successful! Please log in.')
            return redirect(url_for('login'))
        return render_template('register.html')

    @app.route('/logout')
    def logout():
        session.pop('user_id', None)
        return redirect(url_for('login'))

    @app.route('/products')
    def products():
        if 'user_id' not in session:
            return redirect(url_for('login'))
        products = Product.query.all()
        return render_template('products.html', products=products)

    @app.route('/product/<int:id>')
    def product_detail(id):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        product = Product.query.get_or_404(id)
        return render_template('product_detail.html', product=product)

    @app.route('/product/create', methods=['GET', 'POST'])
    def create_product():
        if 'user_id' not in session:
            return redirect(url_for('login'))
        if request.method == 'POST':
            name = request.form['name']
            description = request.form['description']
            price = float(request.form['price'])
            category = request.form['category']
            image_url = request.form.get('image_url', '')
            product = Product(name=name, description=description, price=price, category=category, image_url=image_url)
            db.session.add(product)
            db.session.commit()
            flash('Product created successfully!')
            return redirect(url_for('products'))
        return render_template('create_product.html')

    @app.route('/product/<int:id>/update', methods=['GET', 'POST'])
    def update_product(id):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        product = Product.query.get_or_404(id)
        if request.method == 'POST':
            product.name = request.form['name']
            product.description = request.form['description']
            product.price = float(request.form['price'])
            product.category = request.form['category']
            product.image_url = request.form.get('image_url', '')
            db.session.commit()
            flash('Product updated successfully!')
            return redirect(url_for('product_detail', id=product.id))
        return render_template('update_product.html', product=product)

    @app.route('/product/<int:id>/delete', methods=['POST'])
    def delete_product(id):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        product = Product.query.get_or_404(id)
        db.session.delete(product)
        db.session.commit()
        flash('Product deleted successfully!')
        return redirect(url_for('products'))
    
    return app
