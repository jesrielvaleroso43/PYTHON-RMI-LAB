# Python RMI Lab (Java RMI to Pyro5)

A Python version of the Java RMI project
[JAVA_RMI_IV](https://github.com/nix1947/sunway_dpp/tree/master/JAVA_RMI_IV),
built with Pyro5 (Python Remote Objects). The server shares product objects, and
the client calls their methods remotely.

## Files

| Python file | Java equivalent | Purpose |
|---|---|---|
| `product.py` | `Product.java` | Remote interface |
| `server.py` | `Server.java`, `ProductImpl.java`, `ServerImpl.java` | Creates and registers the products |
| `client.py` | `Client.java` | Looks up a product and calls its methods |

`ServerImpl.java` is empty in the original project, so it has no code to translate.

## How to run

1. Install Pyro5:

   ```
   pip install Pyro5
   ```

2. Open a terminal in this folder and start the server. Leave it running:

   ```
   python server.py
   ```

3. Open a second terminal in the same folder and run the client:

   ```
   python client.py
   ```

   Expected output:

   ```
   Name: Laptop
   Description: Lenovo laptop
   Price: 800000.0
   ```

4. Optional: look up another product (`mobile`, `bag` or `charger`):

   ```
   python client.py charger
   ```

Press `Ctrl+C` in the server terminal to stop it.

## Java RMI and Pyro5 equivalents

| Java RMI | Pyro5 |
|---|---|
| `interface Product extends Remote` | Abstract class `Product` |
| `class ProductImpl implements Product` | `ProductImpl(Product)` with `@Pyro5.api.expose` |
| `rmiregistry 9000` | `Pyro5.nameserver.start_ns(...)` |
| `UnicastRemoteObject.exportObject()` | `daemon.register()` |
| `LocateRegistry.getRegistry()` | `Pyro5.api.locate_ns()` |
| `registry.bind()` | `registry.register()` |
| `registry.lookup()` | `registry.lookup()` and `Pyro5.api.Proxy()` |

## Differences from the Java version

- The registry starts inside `server.py`, so no separate `rmiregistry` terminal is needed.
- The Java server registers the Mobile product as `"ram"`. Here it is `"mobile"`.
- The server prints a line each time a client calls a method.
