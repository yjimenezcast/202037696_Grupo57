"""Mapa académico de registros del medidor SDM630.

Este módulo no se conecta a equipos físicos.
Los umbrales son ilustrativos, no certificados.
"""

REGISTROS_SDM630 = {
    "0x00": {
        "nombre": "voltaje l1",
        "fase": "L1",
        "formato": "Float32",
        "umbral_academico": 250,
        "unidad": "V",
    },
    "0x06": {
        "nombre": "corriente l1",
        "fase": "L1",
        "formato": "Float32",
        "umbral_academico": 100,
        "unidad": "A",
    },
    "0x46": {
        "nombre": "frecuencia de red",
        "fase": "Sistema",
        "formato": "Float32",
        "umbral_academico": 52,
        "unidad": "Hz",
    },
}

ALIAS_REGISTROS = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia": "0x46",
    "frecuencia de red": "0x46",
}


def consultar_registro(consulta):
    """Devuelve (dirección, datos) o (dirección, None)."""
    if not isinstance(consulta, str):
        raise TypeError("La consulta debe ser texto.")
    clave = consulta.strip().casefold()
    direccion = ALIAS_REGISTROS.get(clave, clave)
    return direccion, REGISTROS_SDM630.get(direccion)
