import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Datos estructurados del Manual de Técnica Legislativa - HCD Posadas
MODULOS = [
    {
        "id": 1,
        "titulo": "Módulo 1: Introducción y Tipologías Legislativas",
        "descripcion": "Diferenciación entre técnica legislativa externa e interna, e identificación de los cuatro tipos principales de proyectos normativos.",
        "puntos": [
            "Técnica Legislativa Externa: Etapas del trámite parlamentario municipal (Mesa de Entradas -> Comisión -> Orden del Día -> Sesión -> Sanción -> Promulgación).",
            "Técnica Legislativa Interna: Dimensión Formal (estructura externa, agrupamiento) y Material (evitar contradicciones, lagunas y redundancias).",
            "Proyecto de Ordenanza: Proposición general y obligatoria. Encabezado en mayúsculas y negrita: EL HONORABLE CONCEJO DELIBERANTE DE LA CIUDAD DE POSADAS SANCIONA CON FUERZA DE ORDENANZA.",
            "Proyecto de Resolución: Medidas de organización interna del HCD o requerimientos imperativos. Fórmula: RESUELVE:.",
            "Proyecto de Declaración: Expresión de interés municipal o postura del cuerpo. Fórmula: DECLARA:.",
            "Proyecto de Comunicación: Moción dirigida al DEM expresando un deseo o sugerencia. Fórmula: COMUNICA: (Vería con agrado que...)."
        ]
    },
    {
        "id": 2,
        "titulo": "Módulo 2: Estructura del Proyecto y Agrupamiento Temático",
        "descripcion": "Organización lógica del articulado, divisiones formales y uso obligatorio de epígrafes.",
        "puntos": [
            "Agrupamiento Temático Ordenado: Disposiciones Preliminares -> Generales -> Especiales -> Orgánicas/Procedimentales -> Punitivas -> Transitorias.",
            "Numeración de Artículos: Números arábigos, mayúscula y subrayado hasta el punto-guión final (Ej: ARTÍCULO 1.-).",
            "Epígrafes Obligatorios: Rótulo breve y preciso en CADA artículo. No resumen la norma ni reemplazan palabras del texto legal.",
            "Incisos y Subincisos: Incisos numerados (1, 2, 3...) finalizados en punto y coma; subincisos con letras minúsculas (a, b, c...).",
            "Divisiones Complejas: Uso de TÍTULO, CAPÍTULO, SECCIÓN. Evitar la preposición 'de' (Ej. 'Capítulo I - Ámbito de Aplicación').",
            "Anexos Numéricos: Ubicados al final con números romanos (o 'Anexo Único') para tablas, estatutos o convenios."
        ]
    },
    {
        "id": 3,
        "titulo": "Módulo 3: Redacción, Estilo y Formas Verbales",
        "descripcion": "Pautas de sintaxis, imperativo de tiempo presente e incorporación de Lenguaje Claro.",
        "puntos": [
            "Uso Obligatorio del Presente Indicativo: Las normas se redactan en presente (Ej: 'Los habitantes gozan...' en vez de 'gozarán').",
            "Prohibición de Formas Futuras o Subjuntivas Arcaicas: Eliminar formas en '-re', '-se' o '-ra' (Ej: usar 'cuando existe' en lugar de 'cuando existiere').",
            "Prohibición Estricta de Abreviaturas: No se permiten abreviaturas en sanciones de Ordenanza ni en Dictámenes de Comisión.",
            "Lenguaje Directo y Claro: Estilo sobrio, certero y conciso. Preferir construcciones activas y positivas.",
            "Sintaxis Normativa: La norma solo ordena; no incluye teorías, explicaciones didácticas ni argumentos persuasivos en el texto legal.",
            "Uso de Mayúsculas y Acentuación: Reglas ortográficas estrictas para instituciones, comisiones y mayúsculas sostenidas."
        ]
    },
    {
        "id": 4,
        "titulo": "Módulo 4: Lógica Normativa, Modificaciones y Dictámenes",
        "descripcion": "Principios para un sistema jurídico coherente y reglas formales para dictámenes de comisión.",
        "puntos": [
            "Completitud: Ausencia de lagunas o vacíos legales creando categorías genéricas efectivas.",
            "Coherencia e Irreducibilidad: Evitar soluciones contradictorias o redundancia excesiva de normas.",
            "Técnica de Modificación Textual: Siempre modificar el texto directamente de forma exacta. Usar 'bis', 'ter', 'quater' para incorporar nuevos artículos sin alterar la numeración existente.",
            "Derogación y Abrogación Expresa: Especificar exactamente los artículos o normas derogadas/abrogadas. Prohibido usar 'quedan derogadas las normas que se opongan'.",
            "Dictamen de Comisión: Transcripción exacta de la carátula del expediente, interlineado 1,5 y firmas dispuestas en orden reglamentario."
        ]
    },
    {
        "id": 5,
        "titulo": "Módulo 5: Exposición de Motivos y Fundamentos",
        "descripcion": "Estructura del texto de fundamentación que acompaña al proyecto durante su trámite.",
        "puntos": [
            "Naturaleza de los Fundamentos: Acompañan al proyecto para facilitar la discusión técnica e interpretación, pero se archivan tras la sanción.",
            "Estructura Sugerida: Introducción -> Desarrollo (Antecedentes históricos, Motivación político-social, Viabilidad técnico-científica, Adecuación jurídica) -> Conclusión.",
            "Cierre Protocolar Obligatorio: Solicitar formalmente el acompañamiento a los pares ('Por todo lo expuesto, solicito a mis pares el acompañamiento...')."
        ]
    }
]

PLANTILLAS = {
    "ordenanza": {
        "titulo": "Proyecto de Ordenanza",
        "encabezado": "PROYECTO DE ORDENANZA\nEL HONORABLE CONCEJO DELIBERANTE DE LA CIUDAD DE POSADAS\nSANCIONA CON FUERZA DE\nORDENANZA:",
        "estructura": [
            "ARTÍCULO 1.- Ámbito de Aplicación. La presente Ordenanza se aplica a...",
            "ARTÍCULO 2.- Definiciones. A los efectos de esta Ordenanza, se entiende por...",
            "ARTÍCULO 3.- Autoridad de Aplicación. La Autoridad de Aplicación es...",
            "ARTÍCULO 4.- De forma.-"
        ]
    },
    "resolucion": {
        "titulo": "Proyecto de Resolución",
        "encabezado": "PROYECTO DE RESOLUCIÓN\nEL HONORABLE CONCEJO DELIBERANTE DE LA CIUDAD DE POSADAS\nRESUELVE:",
        "estructura": [
            "ARTÍCULO 1.- Aprobar la solicitud presentada por [Nombre del solicitante] respecto a...",
            "ARTÍCULO 2.- Remitir copia de la presente Resolución a...",
            "ARTÍCULO 3.- Archivar el expediente correspondiente.-"
        ]
    },
    "declaracion": {
        "titulo": "Proyecto de Declaración",
        "encabezado": "PROYECTO DE DECLARACIÓN\nEL HONORABLE CONCEJO DELIBERANTE DE LA CIUDAD DE POSADAS\nDECLARA:",
        "estructura": [
            "ARTÍCULO 1.- De Interés Municipal la actividad/evento [Nombre del Evento] a realizarse el día...",
            "ARTÍCULO 2.- Remitir copia de la presente Declaración a los organismos pertinentes.-"
        ]
    },
    "comunicacion": {
        "titulo": "Proyecto de Comunicación",
        "encabezado": "PROYECTO DE COMUNICACIÓN\nEL HONORABLE CONCEJO DELIBERANTE DE LA CIUDAD DE POSADAS\nCOMUNICA:",
        "estructura": [
            "ARTÍCULO 1.- Que vería con agrado que el Departamento Ejecutivo Municipal, a través de la Secretaría correspondiente, realice las gestiones para...",
            "ARTÍCULO 2.- De forma.-"
        ]
    }
}

PREGUNTAS_TEST = [
    {
        "id": 1,
        "pregunta": "¿Cuál es el tiempo y modo verbal obligatorio para redactar los preceptos legales en una Ordenanza?",
        "opciones": ["Futuro del modo indicativo", "Presente del modo indicativo", "Presente del modo subjuntivo", "Pretérito imperativo"],
        "correcta": 1,
        "explicacion": "El Capítulo III establece que los preceptos legales deben formularse en tiempo presente del modo indicativo para mantener relación directa con su aplicación."
    },
    {
        "id": 2,
        "pregunta": "¿Está permitido el uso de abreviaturas en el texto de las Ordenanzas sancionadas?",
        "opciones": ["Sí, para ahorrar espacio.", "Solo en incisos secundarios.", "No, existe prohibición estricta de abreviaturas en las sanciones y dictámenes.", "Sí, si se aclaran al final."],
        "correcta": 2,
        "explicacion": "El Capítulo VI prohíbe taxativamente el uso de abreviaturas de cualquier tipo en las sanciones de Cámara y en Dictámenes de Comisión."
    },
    {
        "id": 3,
        "pregunta": "Al incorporar un nuevo artículo entre el Artículo 4º y el Artículo 5º de una Ordenanza existente, ¿cómo debe numerarse?",
        "opciones": ["Renumerar todos los artículos siguientes.", "Asignar el número 4º bis.", "Llamarlo Artículo 4.1.", "Llamarlo Artículo Nuevo."],
        "correcta": 1,
        "explicacion": "El Capítulo I del Título IV establece que al agregar artículos se debe usar el número anterior seguido de 'bis', 'ter', 'quater', etc., para no alterar la numeración existente."
    },
    {
        "id": 4,
        "pregunta": "¿Qué función cumple el epígrafe en un artículo?",
        "opciones": ["Resumir la fundamentación del proyecto.", "Identificar el tema breve y precisamente sin reemplazar palabras del texto legal.", "Dar explicaciones didácticas al ciudadano.", "Sustituir el título del capítulo."],
        "correcta": 1,
        "explicacion": "El epígrafe es el rótulo indicativo del tema del artículo, debe ser claro, breve y figurar en todos los artículos."
    }
]

@app.route("/")
def index():
    return render_template("index.html", modulos=MODULOS, preguntas=PREGUNTAS_TEST)

@app.route("/api/plantilla/<tipo>")
def obtener_plantilla(tipo):
    plantilla = PLANTILLAS.get(tipo.lower())
    if not plantilla:
        return jsonify({"error": "Tipo no encontrado"}), 404
    return jsonify(plantilla)

@app.route("/api/validar_articulo", methods=["POST"])
def validar_articulo():
    data = request.json or {}
    texto = data.get("texto", "")
    observaciones = []

    if not texto.strip():
        return jsonify({"valido": False, "errores": ["El texto está vacío."]})

    # Verificaciones
    if "podrán" in texto.lower() or "deberán" in texto.lower() or "será" in texto.lower():
        observaciones.append("Detectado verbo en futuro ('podrán', 'deberán', 'será'). La Técnica Legislativa exige usar PRESENTE DEL MODO INDICATIVO (ej: 'pueden', 'deben', 'es').")

    if "ARTÍCULO" not in texto.upper() and "ARTICULO" not in texto.upper():
        observaciones.append("No se detecta el encabezado de artículo estándar (ej: 'ARTÍCULO 1.-').")

    if ".-" not in texto and ".- " not in texto:
        observaciones.append("Falta el formato de separación punto y guión (.-) tras el número de artículo o epígrafe.")

    if any(abrev in texto for abrev in ["Art.", "Ord.", "Res.", "DTO.", "inc.", "pág."]):
        observaciones.append("Detectada abreviatura no permitida. En sanciones y dictámenes está prohibido el uso de abreviaturas.")

    es_valido = len(observaciones) == 0
    return jsonify({
        "valido": es_valido,
        "observaciones": observaciones if observaciones else ["¡Excelente! El artículo cumple con las reglas básicas de Técnica Legislativa."]
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=True)