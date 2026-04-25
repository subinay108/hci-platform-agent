import requests

BASE_URL = "http://localhost:3000"


# - Tool 1: search_products
def search_products(query: str, max_price: int = None) -> dict:
    """Search for products based on a query and optional price filter.

    Args:
        query (str): Keyword to search products (e.g., "shoes").
        max_price (int, optional): Maximum price filter.

    Returns:
        dict: status and result or error msg.
    """
    try:
        params = {"query": query}
        res = requests.get(f"{BASE_URL}/api/products", params=params)
        data = res.json()

        if not data.get("success"):
            return {
                "status": "error",
                "error_message": data.get("error", "Failed to fetch products"),
            }

        products = data.get("products", [])

        if max_price is not None:
            products = [p for p in products if p["price"] <= max_price]

        return {
            "status": "success",
            "products": products
        }

    except Exception as e:
        return {
            "status": "error",
            "error_message": str(e)
        }


# - Tool 2: add_to_cart
def add_to_cart(agent_id: str, product_id: str, quantity: int) -> dict:
    """Add a product to the cart.

    Args:
        agent_id (str): Agent/User ID.
        product_id (str): Product ID.
        quantity (int): Number of items.

    Returns:
        dict: status and result or error msg.
    """
    try:
        user_id = "691047a371a0b824b6ac5ac6"
        res = requests.post(
            f"{BASE_URL}/api/cart/add",
            json={
                "product_id": product_id,
                "quantity": quantity
            },
            headers={
                "x-user-id": user_id
            }
        )

        data = res.json()

        if not data.get("success"):
            return {
                "status": "error",
                "error_message": data.get("error", "Failed to add to cart"),
            }

        return {
            "status": "success",
            "cart": data.get("cart")
        }

    except Exception as e:
        return {
            "status": "error",
            "error_message": str(e)
        }


# - Tool 3: checkout
def checkout(agent_id: str, shipping_address: dict, payment_method: str) -> dict:
    """Place an order using the current cart.

    Args:
        agent_id (str): Agent/User ID.
        shipping_address (dict): Shipping details.
        payment_method (str): Payment method (e.g., "COD").

    Returns:
        dict: status and result or error msg.
    """
    try:
        res = requests.post(
            f"{BASE_URL}/api/checkout",
            json={
                "shippingAddress": shipping_address,
                "paymentMethod": payment_method
            },
            headers={
                "x-user-id": agent_id
            }
        )

        data = res.json()

        if not data.get("success"):
            return {
                "status": "error",
                "error_message": data.get("error", "Checkout failed"),
            }

        return {
            "status": "success",
            "order": data.get("order")
        }

    except Exception as e:
        return {
            "status": "error",
            "error_message": str(e)
        }