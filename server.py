"""Equivalent of Server.java and ProductImpl.java (ServerImpl.java is empty)."""
import threading

import Pyro5.api
import Pyro5.nameserver

from product import Product, REGISTRY_HOST, REGISTRY_PORT


@Pyro5.api.expose  # allows clients to call these methods remotely
class ProductImpl(Product):

    def __init__(self, name, description, price):
        self.name = name
        self.description = description
        self.price = price

    def get_name(self):
        print(f"Client called get_name() on {self.name}")
        return self.name

    def get_description(self):
        print(f"Client called get_description() on {self.name}")
        return self.description

    def get_price(self):
        print(f"Client called get_price() on {self.name}")
        return self.price


def start_registry():
    """Start the Pyro name server in the background (Java: rmiregistry 9000)."""
    _, ns_daemon, _ = Pyro5.nameserver.start_ns(REGISTRY_HOST, REGISTRY_PORT)
    threading.Thread(target=ns_daemon.requestLoop, daemon=True).start()


def main():
    print("Server is booting....")
    start_registry()

    # Create the objects that will be shared with clients.
    products = {
        "laptop": ProductImpl("Laptop", "Lenovo laptop", 800000.0),
        "mobile": ProductImpl("Mobile", "MI 9 mobile", 24000.0),
        "bag": ProductImpl("Bag", "Branded bag", 800.0),
        "charger": ProductImpl("Charger", "MI Charger", 230.0),
    }

    daemon = Pyro5.api.Daemon(host=REGISTRY_HOST)
    registry = Pyro5.api.locate_ns(REGISTRY_HOST, REGISTRY_PORT)

    for name, product in products.items():
        uri = daemon.register(product)  # Java: UnicastRemoteObject.exportObject()
        registry.register(name, uri)    # Java: registry.bind()
        print(f"Registered: {name}")

    print("Server is ready. Press Ctrl+C to stop.")
    daemon.requestLoop()  # wait for client calls


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Server stopped.")
    except Exception as e:
        print("Server error:", e)
