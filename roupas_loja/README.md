# Clothing Store Web Application

A full-stack web application for managing a clothing store, built with Flask, SQLAlchemy, HTML, CSS, and JavaScript.

## Features

- User authentication (login/register)
- Product management (CRUD operations)
- Responsive web interface
- SQLite database
- Session management

## Installation

1. Clone or download the project files.

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   python database.py
   ```

4. Open your web browser and navigate to `http://127.0.0.1:5000/`

## Usage

1. **Register**: Create a new account using the registration form.
2. **Login**: Log in with your credentials.
3. **View Products**: Browse all products on the home page.
4. **Manage Products**: Add, view, edit, or delete products from the Products page.

## Project Structure

```
roupas_loja/
├── database.py          # Main Flask application
├── requirements.txt     # Python dependencies
├── templates/           # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── products.html
│   ├── product_detail.html
│   ├── create_product.html
│   └── update_product.html
└── static/              # CSS and JavaScript files
    ├── style.css
    └── script.js
```

## Database Models

- **User**: Stores user information for authentication
- **Product**: Stores product details (name, description, price, category, image)

## Routes

- `/`: Home page (requires login)
- `/login`: User login
- `/register`: User registration
- `/logout`: User logout
- `/products`: List all products
- `/product/<id>`: View product details
- `/product/create`: Create new product
- `/product/<id>/update`: Update existing product
- `/product/<id>/delete`: Delete product

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLAlchemy with SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **Authentication**: Werkzeug security

## Security Features

- Password hashing
- Session management
- CSRF protection
- Input validation

## Future Enhancements

- User roles and permissions
- Shopping cart functionality
- Payment integration
- Product search and filtering
- Image upload functionality
- Admin dashboard