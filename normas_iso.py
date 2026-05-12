"""
Script de consulta de normas ISO/IEC aplicadas a calidad de software.
Practica de la Guia 7 - Estandares y Metricas de Calidad de Software.
Autor: Felipe Tabares
"""

NORMAS_ISO = {
    "ISO 9000": "Sistema de gestion de calidad. Conceptos y vocabulario aplicable a cualquier organizacion.",
    "ISO 9001": "Requisitos para implementar un sistema de gestion de calidad certificable.",
    "ISO/IEC 9126": "Modelo de calidad del producto software (reemplazada por la familia 25000).",
    "ISO/IEC 12207": "Procesos del ciclo de vida del software.",
    "ISO/IEC 14598": "Evaluacion del producto software (reemplazada por la 25040).",
    "ISO/IEC 25000 (SQuaRE)": "Marco general de calidad y evaluacion del producto software.",
    "ISO/IEC 25010": "Modelo de calidad del producto: funcionalidad, fiabilidad, usabilidad, eficiencia, mantenibilidad, portabilidad, seguridad y compatibilidad.",
    "ISO/IEC 25012": "Modelo de calidad de datos.",
    "ISO/IEC 25020": "Marco de referencia para medicion de la calidad del software.",
    "ISO/IEC 25021": "Elementos de medida de calidad.",
    "ISO/IEC 25022": "Medicion de la calidad en uso.",
    "ISO/IEC 25023": "Medicion de la calidad del producto.",
    "ISO/IEC 25024": "Medicion de la calidad de los datos.",
    "ISO/IEC 33001": "Evaluacion de procesos de software (sustituye al SPICE 15504).",
}


def mostrar_normas():
    print("=" * 70)
    print("  NORMAS ISO/IEC APLICADAS A CALIDAD DE SOFTWARE")
    print("=" * 70)
    for codigo, descripcion in NORMAS_ISO.items():
        print(f"\n[{codigo}]")
        print(f"  {descripcion}")
    print("\n" + "=" * 70)
    print(f"  Total de normas listadas: {len(NORMAS_ISO)}")
    print("=" * 70)


def buscar_norma(termino):
    encontradas = {k: v for k, v in NORMAS_ISO.items() if termino.lower() in k.lower() or termino.lower() in v.lower()}
    if not encontradas:
        print(f"No se encontraron normas con el termino '{termino}'.")
        return
    for codigo, descripcion in encontradas.items():
        print(f"[{codigo}] {descripcion}")


if __name__ == "__main__":
    mostrar_normas()
