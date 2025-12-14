# test_stripe.py (temporary test file)
import stripe
from core.config import STRIPE_API_KEY

def test_stripe_key():
    stripe.api_key = STRIPE_API_KEY
    try:
        # Simple test to list customers (should work with valid key)
        customers = stripe.Customer.list(limit=1)
        print("✅ Stripe API key is valid!")
        return True
    except stripe.error.AuthenticationError as e:
        print(f"❌ Stripe authentication failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Stripe error: {e}")
        return False

if __name__ == "__main__":
    test_stripe_key()
