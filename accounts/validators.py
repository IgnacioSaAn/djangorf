from math import degrees
import re
from django.core.exceptions import ValidationError

class NumberValidator:
    def validate(self, password, user=None):
        if not re.search(r'\d', password):
            raise ValidationError(self.get_help_text())

    def get_help_text(self):
        return "La contraseña debe contener al menos un número"

class SpecialCharValidator:
    def validate(self, password, user=None):
        if not re.search(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>/?]', password):
            raise ValidationError(self.get_help_text())
        
    def get_help_text(self):
        return "La contraseña debe contener al menos un carácter especial"