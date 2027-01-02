# Shopping Cart Engine

A shopping cart REST API built with Django and Django REST Framework. Logged-in users can manage their own cart, and totals are calculated on the server.

## Features
- Token authentication
- Product listing
- Add, view, update and remove cart items
- Adding the same product again increases its quantity
- Stock and quantity validation
- Each user can access only their own cart

## Tech Stack
- Python
- Django
- Django REST Framework
- SQLite

## Database Models
- **Product:** name, price, stock, active status
- **Cart:** one per user
- **CartItem:** cart, product, quantity

## Setup
```bash
git clone https://github.com/Anii-byteX/shopping-cart-engine.git
cd shopping-cart-engine
python -m venv myenv
myenv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
On macOS or Linux, activate with `source myenv/bin/activate`.

Add products at `http://127.0.0.1:8000/admin/`.

## API Endpoints

| Method | URL | Purpose | Login needed |
|---|---|---|---|
| POST | `/login/` | Get a token | No |
| GET | `/products/` | List products | No |
| GET | `/cart/` | View cart | Yes |
| POST | `/cart/items/` | Add item | Yes |
| PATCH | `/cart/items/<id>/` | Change quantity | Yes |
| DELETE | `/cart/items/<id>/` | Remove item | Yes |

For protected requests, send this header:
```
Authorization: Token <your-token>
```

## Example

`POST /cart/items/`
```json
{"product": 1, "quantity": 2}
```

## Future Improvements
- Automated tests
- Orders and payments
- Frontend
