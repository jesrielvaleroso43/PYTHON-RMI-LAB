"""Equivalent of Client.java.

Usage: python client.py            (looks up "laptop", like the Java client)
       python client.py charger    (looks up another product)
"""
import sys

import Pyro5.api

from product import REGISTRY_HOST, REGISTRY_PORT


def main():
    product_name = sys.argv[1] if len(sys.argv) > 1 else "laptop"

    # Java: LocateRegistry.getRegistry("127.0.0.1", 9000)
    registry = Pyro5.api.locate_ns(REGISTRY_HOST, REGISTRY_PORT)

    # Java: (Product) registry.lookup("laptop")
    uri = registry.lookup(product_name)

    # The proxy looks like a local object, but each call runs on the server.
    with Pyro5.api.Proxy(uri) as product:
        print("Name:", product.get_name())
        print("Description:", product.get_description())
        print("Price:", product.get_price())


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Exception in client side:", e)
