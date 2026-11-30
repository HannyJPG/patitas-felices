"""Registro de routers modulares de la API Patitas Felices."""

from . import (
    rutas_administracion_crm,
    rutas_agenda_doctor,
    rutas_autenticacion,
    rutas_citas_y_clientes,
    rutas_tienda_y_compras,
    rutas_visor_base_datos,
)

__all__ = [
    "rutas_administracion_crm",
    "rutas_agenda_doctor",
    "rutas_autenticacion",
    "rutas_citas_y_clientes",
    "rutas_tienda_y_compras",
    "rutas_visor_base_datos",
]
