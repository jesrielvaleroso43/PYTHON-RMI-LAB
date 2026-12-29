"""Equivalent of Product.java: the remote interface.

It only says WHAT methods a product has. The actual code for the
methods is in ProductImpl, inside server.py.
"""
from abc import ABC, abstractmethod

# Address of the registry (name server), used by both server and client.
REGISTRY_HOST = "127.0.0.1"
REGISTRY_PORT = 9000


class Product(ABC):

    @abstractmethod
    def get_name(self) -> str:
        ...

    @abstractmethod
    def get_description(self) -> str:
        ...

    @abstractmethod
    def get_price(self) -> float:
        ...
