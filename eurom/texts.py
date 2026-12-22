# eurom/texts.py
#
# Diccionario de textos por idioma (es, en, fr).
# Uso: from eurom.texts import t
#      t("titulo")  → devuelve el texto en el idioma actual (session_state["idioma"])

import streamlit as st

# Emojis de los criterios (comunes a todos los idiomas)
EMOJIS = {
    "aleatorio": "🎲",
    "hots": "🔥",
    "colds": "❄\ufe0f",
    "equilibrado": "⚖\ufe0f",
}

TEXTOS = {
    "es": {
        # --- Cabecera ---
        "titulo": "🍀 EuroMillones",
        "info_desplegable": "ℹ️ Cómo funciona la app",
        "historico_label": "📊 Histórico",
        "historico_formato": "{total} sorteos · {fecha_min} → {fecha_max}",
        "como_se_calculan": "🎯 Cómo se calculan las combinaciones",
        "criterios_explicacion": "Los criterios usan la **frecuencia histórica** de cada número.",
        "hots_desc": "🔥 **Hots**: top 30% más frecuente + un par/terna de alta afinidad estadística.",
        "colds_desc": "❄️ **Colds**: bottom 30% menos frecuente.",
        "equilibrado_desc": "⚖️ **Equilibrado**: combina frecuentes y poco frecuentes.",
        "aleatorio_desc": "🎲 **Aleatorio puro**: sin criterio, selección al azar.",
        "no_afiliado": "**No afiliado a Selae ni Euromillones.**",
        "no_hay_sorteos": "No hay sorteos cargados.",
        "criterios_generacion": "Criterios de generación",
        "n_combs_label": "**🔢 Nº combinaciones**",
        "n_combs_help": "Número de combinaciones a generar (1-6)",
        "descripcion_app": (
            "Genera combinaciones de EuroMillones con criterios estadísticos. <br>"
            "Los sorteos son aleatorios: ninguna combinación garantiza premios. <br><br>"
        ),

        # --- Generador ---
        "criterio_n": "Criterio {n}",
        "generar_1": "🎯 Generar combinación",
        "generar_n": "🎯 Generar combinaciones",

        # --- Comb display ---
        "popover_criterio": "📊 Criterio",
        "criterio_label": "**Criterio:** {crit}",
        "numeros": "Números",
        "estrellas": "Estrellas",
        "tabla_n": "Nº",
        "tabla_frecuencia": "Frecuencia",
        "tabla_pct": "% sorteos",
        "tabla_motivo": "Motivo",
        "motivo_afinidad": "afinidad",
        "motivo_top30": "top 30%",
        "caption_pct": "El % indica en cuántos sorteos ha aparecido el número/estrella.",
        "leyenda_afinidad": "**afinidad**: número incluido en un par o terna de alta afinidad estadística.",
        "leyenda_top30": "**top 30%**: número elegido entre el 30% más frecuente del histórico.",
        "etiqueta_muy_frecuente": "muy frecuente",
        "etiqueta_frecuente": "frecuente",
        "etiqueta_normal": "normal",
        "etiqueta_poco_frecuente": "poco frecuente",
        "etiqueta_muy_poco_frecuente": "muy poco frecuente",

        # --- Consulta ---
        "consultar_sorteos": "📋 Consultar sorteos",
        "modo_consulta": "**Modo de consulta**",
        "por_numero": "🔢 Por número de sorteos",
        "por_fechas": "📅 Por rango de fechas",
        "n_sorteos_label": "Nº de sorteos a mostrar",
        "desde": "Desde",
        "hasta": "Hasta",
        "consultar_btn": "Consultar",
        "error_fechas": "La fecha 'Desde' no puede ser posterior a 'Hasta'.",
        "sin_sorteos_rango": "No hay sorteos en ese rango de fechas.",
        "sin_sorteos": "No hay sorteos para mostrar.",
        "mes_titulo": "📅 {mes} ({n} sorteos)",

        # --- Aviso_responsable ---
        "aviso_responsable": ("Ninguna combinación generada garantiza premios: el resultado del sorteo es aleatorio.<br><br>"
        "Juega con responsabilidad.<br>"
        "Solo adultos (18+)"
        ),

        # --- Footer ---
        "copyright": "🍀 © {year} EuroMillones · v1.0",
        "contacto": "Contacto",
        
        # --- Criterios (nombre visible, sin emoji) ---
        "crit_aleatorio": "Aleatorio puro",
        "crit_hots": "Hots",
        "crit_colds": "Colds",
        "crit_equilibrado": "Equilibrado",

        # --- Descripciones de los criterios ---
        "desc_aleatorio": "5 números y 2 estrellas al azar, sin ningún criterio estadístico.",
        "desc_hots": "Se priorizan los números y estrellas que más han salido en el histórico.",
        "desc_colds": "Se priorizan los que menos han salido.",
        "desc_equilibrado": "Mezcla de Hots y Colds: 3 Hots + 2 Colds en números, 1+1 en estrellas.",

        # --- Motivos ---
        "motivo_colds": "elegido por estar entre los menos frecuentes",
        "motivo_alta_afinidad": "elegido por alta afinidad",
        "motivo_top30_num": "elegido del top 30% más frecuente",
        "motivo_top30_estrella": "elegida del top 30% más frecuente",        
    },

    "en": {
        # --- Cabecera ---
        "titulo": "🍀 EuroMillions",
        "info_desplegable": "ℹ️ How the app works",
        "historico_label": "📊 History",
        "historico_formato": "{total} draws · {fecha_min} → {fecha_max}",
        "como_se_calculan": "🎯 How combinations are calculated",
        "criterios_explicacion": "The criteria use the **historical frequency** of each number.",
        "hots_desc": "🔥 **Hots**: top 30% most frequent + a pair/triple with high statistical affinity.",
        "colds_desc": "❄️ **Colds**: bottom 30% least frequent.",
        "equilibrado_desc": "⚖️ **Balanced**: combines frequent and infrequent numbers.",
        "aleatorio_desc": "🎲 **Pure random**: no criteria, random selection.",
        "no_afiliado": "**Not affiliated with Selae or EuroMillions.**",
        "no_hay_sorteos": "No draws loaded.",
        "criterios_generacion": "Generation criteria",
        "n_combs_label": "**🔢 Number of combinations**",
        "n_combs_help": "Number of combinations to generate (1-6)",
        "descripcion_app": (
            "Generates EuroMillions combinations with statistical criteria. <br>"
            "Draws are random: no combination guarantees prizes. <br><br>"
        ),

        # --- Generador ---
        "criterio_n": "Criterion {n}",
        "generar_1": "🎯 Generate combination",
        "generar_n": "🎯 Generate combinations",

        # --- Comb display ---
        "popover_criterio": "📊 Criteria",
        "criterio_label": "**Criterion:** {crit}",
        "numeros": "Numbers",
        "estrellas": "Stars",
        "tabla_n": "No.",
        "tabla_frecuencia": "Frequency",
        "tabla_pct": "% draws",
        "tabla_motivo": "Reason",
        "motivo_afinidad": "affinity",
        "motivo_top30": "top 30%",
        "caption_pct": "The % indicates in how many draws the number/star has appeared.",
        "leyenda_afinidad": "**affinity**: number included in a pair or triple with high statistical affinity.",
        "leyenda_top30": "**top 30%**: number chosen from the 30% most frequent in history.",
        "etiqueta_muy_frecuente": "very frequent",
        "etiqueta_frecuente": "frequent",
        "etiqueta_normal": "normal",
        "etiqueta_poco_frecuente": "infrequent",
        "etiqueta_muy_poco_frecuente": "very infrequent",

        # --- Consulta ---
        "consultar_sorteos": "📋 Query draws",
        "modo_consulta": "**Query mode**",
        "por_numero": "🔢 By number of draws",
        "por_fechas": "📅 By date range",
        "n_sorteos_label": "Number of draws to show",
        "desde": "From",
        "hasta": "To",
        "consultar_btn": "Query",
        "error_fechas": "The 'From' date cannot be later than the 'To' date.",
        "sin_sorteos_rango": "No draws in that date range.",
        "sin_sorteos": "No draws to show.",
        "mes_titulo": "📅 {mes} ({n} draws)",

        # --- Aviso_responsable ---
        "aviso_responsable": (
            "No generated combination guarantees prizes: the draw result is random.<br><br>"
            "Play responsibly.<br>"
            "Adults only (18+)."
        ),

        # --- Footer ---
        "copyright": "🍀 © {year} EuroMillions · v1.0",
        "contacto": "Contact",

        # --- Criterios ---
        "crit_aleatorio": "Pure random",
        "crit_hots": "Hots",
        "crit_colds": "Colds",
        "crit_equilibrado": "Balanced",

        # --- Descripciones de los criterios ---
        "desc_aleatorio": "5 numbers and 2 stars at random, with no statistical criteria.",
        "desc_hots": "Numbers and stars that have appeared most in history are prioritized.",
        "desc_colds": "Those that have appeared least are prioritized.",
        "desc_equilibrado": "Mix of Hots and Colds: 3 Hots + 2 Colds in numbers, 1+1 in stars.",

        # --- Motivos ---
        "motivo_colds": "chosen from the least frequent",
        "motivo_alta_afinidad": "chosen for high affinity",
        "motivo_top30_num": "chosen from the top 30% most frequent",
        "motivo_top30_estrella": "chosen from the top 30% most frequent",        
    },

    "fr": {
        # --- Cabecera ---
        "titulo": "🍀 EuroMillions",
        "info_desplegable": "ℹ️ Comment fonctionne l'application",
        "historico_label": "📊 Historique",
        "historico_formato": "{total} tirages · {fecha_min} → {fecha_max}",
        "como_se_calculan": "🎯 Comment les combinaisons sont calculées",
        "criterios_explicacion": "Les critères utilisent la **fréquence historique** de chaque numéro.",
        "hots_desc": "🔥 **Hots** : top 30% les plus fréquents + une paire/triplet à haute affinité statistique.",
        "colds_desc": "❄️ **Colds** : bottom 30% les moins fréquents.",
        "equilibrado_desc": "⚖️ **Équilibré** : combine fréquents et peu fréquents.",
        "aleatorio_desc": "🎲 **Aléatoire pur** : sans critère, sélection au hasard.",
        "no_afiliado": "**Non affilié à Selae ni EuroMillions.**",
        "no_hay_sorteos": "Aucun tirage chargé.",
        "criterios_generacion": "Critères de génération",
        "n_combs_label": "**🔢 Nombre de combinaisons**",
        "n_combs_help": "Nombre de combinaisons à générer (1-6)",
        "descripcion_app": (
            "Génère des combinaisons EuroMillions avec des critères statistiques. <br>"
            "Les tirages sont aléatoires : aucune combinaison ne garantit de gains. <br><br>"
        ),

        # --- Generador ---
        "criterio_n": "Critère {n}",
        "generar_1": "🎯 Générer la combinaison",
        "generar_n": "🎯 Générer les combinaisons",

        # --- Comb display ---
        "popover_criterio": "📊 Critère",
        "criterio_label": "**Critère :** {crit}",
        "numeros": "Numéros",
        "estrellas": "Étoiles",
        "tabla_n": "N°",
        "tabla_frecuencia": "Fréquence",
        "tabla_pct": "% tirages",
        "tabla_motivo": "Raison",
        "motivo_afinidad": "affinité",
        "motivo_top30": "top 30 %",
        "caption_pct": "Le % indique dans combien de tirages le numéro/étoile est apparu.",
        "leyenda_afinidad": "**affinité** : numéro inclus dans une paire ou un triplet à haute affinité statistique.",
        "leyenda_top30": "**top 30%** : numéro choisi parmi les 30% les plus fréquents de l'historique.",
        "etiqueta_muy_frecuente": "très fréquent",
        "etiqueta_frecuente": "fréquent",
        "etiqueta_normal": "normal",
        "etiqueta_poco_frecuente": "peu fréquent",
        "etiqueta_muy_poco_frecuente": "très peu fréquent",

        # --- Consulta ---
        "consultar_sorteos": "📋 Consulter les tirages",
        "modo_consulta": "**Mode de consultation**",
        "por_numero": "🔢 Par nombre de tirages",
        "por_fechas": "📅 Par plage de dates",
        "n_sorteos_label": "Nombre de tirages à afficher",
        "desde": "Depuis",
        "hasta": "Jusqu'à",
        "consultar_btn": "Consulter",
        "error_fechas": "La date 'Depuis' ne peut pas être postérieure à 'Jusqu'à'.",
        "sin_sorteos_rango": "Aucun tirage dans cette plage de dates.",
        "sin_sorteos": "Aucun tirage à afficher.",
        "mes_titulo": "📅 {mes} ({n} tirages)",

        # --- Aviso_responsable ---
        "aviso_responsable": (
            "Aucune combinaison générée ne garantit de gains : le résultat du tirage est aléatoire.<br><br>"
            "Jouez de manière responsable.<br>"
            "Réservé aux adultes (18+)."
        ),

        # --- Footer ---
        "copyright": "🍀 © {year} EuroMillions · v1.0",
        "contacto": "Contact",

        # --- Criterios ---
        "crit_aleatorio": "Aléatoire pur",
        "crit_hots": "Hots",
        "crit_colds": "Colds",
        "crit_equilibrado": "Équilibré",

        # --- Descripciones de los criterios ---
        "desc_aleatorio": "5 numéros et 2 étoiles au hasard, sans aucun critère statistique.",
        "desc_hots": "Les numéros et étoiles les plus sortis dans l'historique sont prioritaires.",
        "desc_colds": "Ceux qui sont le moins sortis sont prioritaires.",
        "desc_equilibrado": "Mélange de Hots et Colds : 3 Hots + 2 Colds en numéros, 1+1 en étoiles.",

        # --- Motivos ---
        "motivo_colds": "choisi parmi les moins fréquents",
        "motivo_alta_afinidad": "choisi pour haute affinité",
        "motivo_top30_num": "choisi parmi le top 30% les plus fréquents",
        "motivo_top30_estrella": "choisi parmi le top 30% les plus fréquents",
    },
}

def t(clave: str) -> str:
    """Devuelve el texto de la clave en el idioma actual."""
    idioma = st.session_state.get("idioma", "es")
    return TEXTOS.get(idioma, TEXTOS["es"]).get(clave, clave)

def t_format(clave: str, **kwargs) -> str:
    """Devuelve el texto de la clave formateado con los kwargs."""
    return t(clave).format(**kwargs)

def emoji_criterio(crit: str) -> str:
    """Devuelve el emoji del criterio (común a todos los idiomas)."""
    return EMOJIS.get(crit, "")    