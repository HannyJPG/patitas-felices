"""Registro de routers modulares de la API Patitas Felices."""

from . import (
    admin_crm_router,
    authentication_router,
    citas_cliente_router,
    database_inspector_router,
    doctor_agenda_router,
    tienda_checkout_router,
)

__all__ = [
    "admin_crm_router",
    "authentication_router",
    "citas_cliente_router",
    "database_inspector_router",
    "doctor_agenda_router",
    "tienda_checkout_router",
]
