"""Repositorios de dominio desacoplados para Microsoft SQL Server (Patrón Repository + Adapter)."""

from .citas_repository import CitasRepositoryMixin
from .mascotas_repository import MascotasRepositoryMixin
from .security_and_whatsapp_adapter import (
    _PBKDF2_PREFIX,
    IWhatsAppNotificationAdapter,
    WhatsAppAdapter,
    es_email_valido,
    hashear_password,
    separar_nombres_apellidos,
    verificar_password,
)
from .tienda_repository import TiendaRepositoryMixin
from .usuarios_repository import UsuariosRepositoryMixin

__all__ = [
    "_PBKDF2_PREFIX",
    "CitasRepositoryMixin",
    "IWhatsAppNotificationAdapter",
    "MascotasRepositoryMixin",
    "TiendaRepositoryMixin",
    "UsuariosRepositoryMixin",
    "WhatsAppAdapter",
    "es_email_valido",
    "hashear_password",
    "separar_nombres_apellidos",
    "verificar_password",
]
