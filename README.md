# Pet Food Supply - Django Web Application

A comprehensive e-commerce platform for pet food supply with user accounts, payment processing, and chatbot features.

## Features

- 🛒 E-commerce functionality with cart and checkout
- 👤 User registration and profiles
- 💳 Stripe payment integration
- 🤖 Interactive chatbot
- 📱 Responsive design
- 🔍 Product search and filtering
- 📦 Order management
- 🚀 Auto-deployment with GitHub Actions

## Quick Start

### Local Development

1. Clone the repository:
```bash
git clone https://github.com/yourusername/petfood-supply.git
cd petfood-supply
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your settings
```

5. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Create superuser:
```bash
python manage.py createsuperuser
```

7. Load sample data:
```bash
python manage.py loaddata fixtures/sample_data.json
```

8. Run development server:
```bash
python manage.py runserver
```

Visit http://localhost:8000

### Production Deployment

#### Option 1: Heroku

1. Install Heroku CLI
2. Create Heroku app:
```bash
heroku create your-app-name
```

3. Set environment variables:
```bash
heroku config:set SECRET_KEY=your-secret-key
heroku config:set DEBUG=False
heroku config:set STRIPE_SECRET_KEY=sk_live_...
```

4. Deploy:
```bash
git push heroku main
```

#### Option 2: DigitalOcean/VPS

1. Set up server with Ubuntu 20.04
2. Install dependencies:
```bash
sudo apt update
sudo apt install python3-pip python3-venv postgresql nginx
```
3. Clone and set up project:
```bash
git clone https://github.com/yourusername/petfood-supply.git
cd petfood-supply
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

4. Configure PostgreSQL and Nginx
5. Set up systemd service for Gunicorn
6. Configure SSL with Let's Encrypt

### GitHub Actions Setup

1. Add repository secrets:
   - `HEROKU_API_KEY`: Your Heroku API key
   - `STRIPE_SECRET_KEY`: Stripe secret key
   - `SECRET_KEY`: Django secret key

2. Push to main branch to trigger deployment

## Configuration

### Environment Variables

- `SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode (True/False)
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts
- `STRIPE_PUBLISHABLE_KEY`: Stripe publishable key
- `STRIPE_SECRET_KEY`: Stripe secret key
- `EMAIL_HOST_USER`: SMTP email username
- `EMAIL_HOST_PASSWORD`: SMTP email password

### Stripe Setup

1. Create Stripe account
2. Get API keys from dashboard
3. Set up webhooks for payment confirmations
4. Configure products in Stripe dashboard

## API Endpoints

- `/api/products/` - List products
- `/api/cart/` - Cart operations
- `/api/orders/` - Order management
- `/api/chatbot/` - Chatbot interactions

## Testing

Run tests:
```bash
python manage.py test
```

With coverage:
```bash
pip install coverage
coverage run --source='.' manage.py test
coverage html
```

## Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Add tests
5. Submit pull request

## License

MIT License - see LICENSE file for details.
"""

print("🚀 Complete Django Pet Food Supply App Created!")
print("\n📁 Project Structure:")
print("- Full e-commerce functionality")
print("- User authentication & profiles")
print("- Stripe payment processing")
print("- Responsive web interface")
print("- GitHub Actions CI/CD")
print("- Production-ready configuration")
print("\n🔧 Next Steps:")
print("1. Create new Django project: django-admin startproject petfood_supply")
print("2. Copy the code above into respective files")
print("3. Set up environment variables")
print("4. Run migrations and start development")
print("5. Push to GitHub for auto-deployment")