"""Repositorios de dominio desacoplados para Microsoft SQL Server (Patrón Repository + Adapter)."""

from .repositorio_citas import CitasRepositoryMixin
from .repositorio_mascotas import MascotasRepositoryMixin
from .seguridad_y_adaptador_whatsapp import (
    _PBKDF2_PREFIX,
    IWhatsAppNotificationAdapter,
    WhatsAppAdapter,
    es_email_valido,
    hashear_password,
    separar_nombres_apellidos,
    verificar_password,
)
from .repositorio_tienda import TiendaRepositoryMixin
from .repositorio_usuarios import UsuariosRepositoryMixin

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
