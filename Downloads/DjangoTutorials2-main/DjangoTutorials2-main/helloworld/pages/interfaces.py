from abc import ABC, abstractmethod
from django.http import HttpRequest

class ImageStorage(ABC):
    @abstractmethod  # obliga a implementar este método en las clases hijas
    def store(self, request: HttpRequest):
        pass