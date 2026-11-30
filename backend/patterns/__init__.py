"""Exportación de los 4 Patrones de Diseño GoF implementados en Python."""

from .adaptador_base_datos import (
    ErrorConexionSQLServer,
    ErrorConsultaSQLServer,
    ErrorRegistroDuplicadoSQLServer,
    IDatabaseAdapter,
    IWhatsAppNotificationAdapter,
    SQLServerDatabaseAdapter,
    WhatsAppAdapter,
    hashear_password,
    obtener_adaptador_bd,
    verificar_password,
)
from .fachada_caja_tienda import (
    ErrorProcesoVenta,
    SubsistemaCRMTransacciones,
    SubsistemaGeneradorPDF,
    SubsistemaInventario,
    TiendaFacade,
)
from .proxy_sesion_seguridad import (
    AuthSessionProxy,
    ErrorSeguridadProxy,
    ISecureController,
    RealClinicController,
    generar_token_jwt,
    verificar_token_jwt,
)
from .estrategia_permisos_rol import (
    AdminRoleStrategy,
    ClientRoleStrategy,
    DoctorRoleStrategy,
    RBACContext,
    RoleAuthorizationStrategy,
)

__all__ = [
    "ErrorConexionSQLServer",
    "ErrorConsultaSQLServer",
    "ErrorRegistroDuplicadoSQLServer",
    "IDatabaseAdapter",
    "IWhatsAppNotificationAdapter",
    "SQLServerDatabaseAdapter",
    "WhatsAppAdapter",
    "hashear_password",
    "obtener_adaptador_bd",
    "verificar_password",
    "TiendaFacade",
    "SubsistemaInventario",
    "SubsistemaCRMTransacciones",
    "SubsistemaGeneradorPDF",
    "ErrorProcesoVenta",
    "ISecureController",
    "RealClinicController",
    "AuthSessionProxy",
    "ErrorSeguridadProxy",
    "generar_token_jwt",
    "verificar_token_jwt",
    "RoleAuthorizationStrategy",
    "ClientRoleStrategy",
    "DoctorRoleStrategy",
    "AdminRoleStrategy",
    "RBACContext",
]
