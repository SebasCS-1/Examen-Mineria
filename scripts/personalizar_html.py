# ============================================================
# PERSONALIZACIÓN DEL INFORME HTML
# Colegio Universitario de Cartago
# Minería de Datos I - Grupo 4
# Metodología CRISP-DM
# ============================================================

import re
from pathlib import Path
from bs4 import BeautifulSoup


# ============================================================
# 1. CONFIGURACIÓN DE RUTAS
# ============================================================

RAIZ = Path(__file__).resolve().parent.parent

CARPETA_NOTEBOOK = RAIZ / "notebook"
CARPETA_ESTILOS = RAIZ / "estilos"
CARPETA_ENTREGABLES = RAIZ / "Entregables"

HTML_ORIGINAL = (
    CARPETA_NOTEBOOK /
    "ExamenFinal_MD_BD-152_IIIC2026.html"
)

HTML_FINAL = CARPETA_ENTREGABLES / "Informe_Final.html"

ARCHIVO_CSS = CARPETA_ESTILOS / "styles.css"
ARCHIVO_JS = CARPETA_ESTILOS / "scripts.js"

TITULO = (
    "Análisis y pronóstico de incidentes "
    "delictivos en Costa Rica"
)


# ============================================================
# 2. VALIDACIÓN DE ARCHIVOS
# ============================================================

def validar_archivos():

    archivos = [
        HTML_ORIGINAL,
        ARCHIVO_CSS,
        ARCHIVO_JS
    ]

    for archivo in archivos:

        if not archivo.is_file():
            raise FileNotFoundError(
                f"No se encontró el archivo: {archivo}"
            )

    CARPETA_ENTREGABLES.mkdir(
        parents=True,
        exist_ok=True
    )


# ============================================================
# 3. LECTURA DEL HTML ORIGINAL
# ============================================================

def cargar_html():

    html = HTML_ORIGINAL.read_text(
        encoding="utf-8"
    )

    soup = BeautifulSoup(html, "html.parser")

    if not soup.select(".jp-Cell"):
        raise ValueError(
            "El archivo no contiene celdas de Jupyter."
        )

    return soup


# ============================================================
# 4. FUNCIONES AUXILIARES
# ============================================================

def texto_encabezado(encabezado):

    return encabezado.get_text(
        " ",
        strip=True
    ).replace("¶", "").strip()


def crear_elemento(soup, etiqueta, clase=None, texto=None):

    elemento = soup.new_tag(etiqueta)

    if clase:
        elemento["class"] = clase

    if texto:
        elemento.string = texto

    return elemento


def crear_desplegable(soup, titulo, identificador, clase):

    bloque = crear_elemento(
        soup,
        "details",
        clase
    )

    bloque["id"] = identificador

    encabezado = crear_elemento(
        soup,
        "summary",
        f"{clase}-titulo",
        titulo
    )

    contenido = crear_elemento(
        soup,
        "div",
        f"{clase}-contenido"
    )

    bloque.append(encabezado)
    bloque.append(contenido)

    return bloque, contenido


# ============================================================
# 5. ORGANIZACIÓN DE FASES Y APARTADOS
# ============================================================

def organizar_contenido(soup):

    celdas = list(soup.select(".jp-Cell"))

    contenido = crear_elemento(
        soup,
        "main",
        "contenido-principal"
    )

    contenido["id"] = "contenido-principal"

    introduccion = crear_elemento(
        soup,
        "section",
        "introduccion"
    )

    contenido.append(introduccion)

    fases = []

    fase_actual = None
    numero_fase = None

    pila_secciones = []
    identificadores = set()

    contador = 0

    patron_fase = re.compile(
        r"^Fase\s+([1-6])\b",
        re.IGNORECASE
    )

    patron_apartado = re.compile(
        r"^([1-6](?:\.\d+)+)\b"
    )

    def destino_actual():

        if pila_secciones:
            return pila_secciones[-1]["contenido"]

        if fase_actual is not None:
            return fase_actual["contenido"]

        return introduccion

    def procesar_encabezado(encabezado):

        nonlocal fase_actual
        nonlocal numero_fase
        nonlocal contador

        titulo = texto_encabezado(encabezado)

        coincidencia_fase = patron_fase.match(titulo)
        coincidencia_apartado = patron_apartado.match(titulo)

        # ----------------------------------------------------
        # Detectar únicamente las fases principales (H1)
        # ----------------------------------------------------

        if encabezado.name == "h1" and coincidencia_fase:

            numero_fase = coincidencia_fase.group(1)
            identificador = f"fase-{numero_fase}"

            if identificador in identificadores:
                raise ValueError(
                    f"Fase principal duplicada: {titulo}"
                )

            identificadores.add(identificador)

            bloque, interior = crear_desplegable(
                soup,
                titulo,
                identificador,
                "fase"
            )

            contenido.append(bloque)

            fase_actual = {
                "id": identificador,
                "titulo": titulo,
                "contenido": interior,
                "secciones": []
            }

            fases.append(fase_actual)

            pila_secciones.clear()

            return True

        # ----------------------------------------------------
        # Detectar apartados y subapartados numerados
        # ----------------------------------------------------

        if fase_actual is not None and coincidencia_apartado:

            numero = coincidencia_apartado.group(1)

            if numero.split(".")[0] != numero_fase:
                return False

            nivel = numero.count(".")

            identificador = (
                "apartado-" + numero.replace(".", "-")
            )

            if identificador in identificadores:
                return False

            identificadores.add(identificador)

        # ----------------------------------------------------
        # Detectar encabezados secundarios sin numeración
        # ----------------------------------------------------

        elif fase_actual is not None:

            contador += 1

            identificador = f"seccion-{contador}"

            if titulo.lower() == "conclusión":
                nivel = 1

            elif pila_secciones:

                nivel = (
                    pila_secciones[-1]["nivel"] + 1
                    if pila_secciones[-1]["numerado"]
                    else pila_secciones[-1]["nivel"]
                )

            else:
                nivel = 1

        else:
            return False

        # ----------------------------------------------------
        # Determinar la jerarquía de las secciones
        # ----------------------------------------------------

        while (
            pila_secciones
            and pila_secciones[-1]["nivel"] >= nivel
        ):
            pila_secciones.pop()

        if pila_secciones:

            padre = pila_secciones[-1]
            destino = padre["contenido"]
            lista_secciones = padre["secciones"]

        else:

            destino = fase_actual["contenido"]
            lista_secciones = fase_actual["secciones"]

        bloque, interior = crear_desplegable(
            soup,
            titulo,
            identificador,
            "apartado"
        )

        destino.append(bloque)

        seccion = {
            "id": identificador,
            "titulo": titulo,
            "nivel": nivel,
            "numerado": bool(coincidencia_apartado),
            "contenido": interior,
            "secciones": []
        }

        lista_secciones.append(seccion)
        pila_secciones.append(seccion)

        return True

    # --------------------------------------------------------
    # Recorrer todas las celdas originales del notebook
    # --------------------------------------------------------

    for celda in celdas:

        es_markdown = (
            "jp-MarkdownCell" in celda.get("class", [])
        )

        if not es_markdown:

            # Conservar código y resultados completos
            destino_actual().append(celda.extract())
            continue

        renderizado = celda.select_one(".jp-RenderedHTMLCommon")

        if renderizado is None:

            destino_actual().append(celda.extract())
            continue

        # Procesar cada elemento de la celda Markdown.
        # Una misma celda puede contener varios encabezados.

        for elemento in list(renderizado.children):

            es_encabezado = (
                getattr(elemento, "name", None)
                in ["h1", "h2", "h3", "h4", "h5", "h6"]
            )

            if es_encabezado:

                if procesar_encabezado(elemento):
                    continue

            destino_actual().append(elemento.extract())

        celda.decompose()

    # --------------------------------------------------------
    # Validar que se encontraron las seis fases
    # --------------------------------------------------------

    if len(fases) != 6:

        raise ValueError(
            f"Se esperaban 6 fases, "
            f"pero se encontraron {len(fases)}."
        )

    return contenido, fases


# ============================================================
# 6. CREACIÓN DEL ÍNDICE LATERAL
# ============================================================

def crear_indice(soup, fases):

    indice = crear_elemento(
        soup,
        "aside",
        "indice-lateral"
    )

    indice["id"] = "indice-lateral"

    titulo = crear_elemento(
        soup,
        "h2",
        "indice-titulo",
        "Índice de contenidos"
    )

    indice.append(titulo)

    navegacion = soup.new_tag("nav")

    def agregar_secciones(secciones, contenedor):

        for seccion in secciones:

            if seccion["secciones"]:

                grupo = crear_elemento(
                    soup,
                    "details",
                    "indice-subgrupo"
                )

                resumen = crear_elemento(
                    soup,
                    "summary",
                    texto=seccion["titulo"]
                )

                grupo.append(resumen)

                enlace = soup.new_tag(
                    "a",
                    href=f"#{seccion['id']}"
                )

                enlace.string = "Ver apartado"

                grupo.append(enlace)

                agregar_secciones(
                    seccion["secciones"],
                    grupo
                )

                contenedor.append(grupo)

            else:

                enlace = soup.new_tag(
                    "a",
                    href=f"#{seccion['id']}"
                )

                enlace["class"] = "indice-enlace"
                enlace.string = seccion["titulo"]

                contenedor.append(enlace)

    for fase in fases:

        grupo = crear_elemento(
            soup,
            "details",
            "indice-fase"
        )

        resumen = crear_elemento(
            soup,
            "summary",
            texto=fase["titulo"]
        )

        grupo.append(resumen)

        enlace = soup.new_tag(
            "a",
            href=f"#{fase['id']}"
        )

        enlace.string = "Ver fase completa"

        grupo.append(enlace)

        agregar_secciones(
            fase["secciones"],
            grupo
        )

        navegacion.append(grupo)

    indice.append(navegacion)

    return indice


# ============================================================
# 7. CREACIÓN DE LA PORTADA
# ============================================================

def crear_portada(soup):

    portada = crear_elemento(
        soup,
        "header",
        "portada"
    )

    portada["id"] = "inicio"

    # --------------------------------------------------------
    # Repositorio del proyecto
    # --------------------------------------------------------

    repositorio = "https://github.com/SebasCS-1/Examen-Mineria"

    # --------------------------------------------------------
    # Integrantes y perfiles de GitHub
    # --------------------------------------------------------

    integrantes = [
        (
            "Andrei Calderón Vega",
            "https://github.com/andreyac1397"
        ),
        (
            "Jeriel Eduardo Fonseca Ramírez",
            "https://github.com/jeriel169017-a11y"
        ),
        (
            "Camila Jiménez Gómez",
            "https://github.com/camjg-16"
        ),
        (
            "Sebastián Calvo Solano",
            "https://github.com/SebasCS-1"
        ),
        (
            "Luis Diego Montero Vargas",
            "https://github.com/DiegoMonteroCRC"
        )
    ]

    # --------------------------------------------------------
    # Icono de GitHub integrado mediante SVG
    # --------------------------------------------------------

    icono_github = """
        <svg
            class="github-icono"
            xmlns="http://www.w3.org/2000/svg"
            viewBox="0 0 24 24"
            fill="currentColor"
            aria-hidden="true">

            <path d="
                M12 0C5.37 0 0 5.37 0 12
                c0 5.3 3.44 9.8 8.21 11.39
                .6.11.82-.26.82-.58
                0-.29-.01-1.04-.02-2.04
                -3.34.73-4.04-1.61-4.04-1.61
                -.55-1.39-1.33-1.76-1.33-1.76
                -1.09-.74.08-.73.08-.73
                1.2.08 1.84 1.23 1.84 1.23
                1.07 1.83 2.81 1.3 3.49.99
                .11-.77.42-1.3.76-1.6
                -2.67-.3-5.47-1.33-5.47-5.93
                0-1.31.47-2.38 1.23-3.22
                -.12-.3-.53-1.52.12-3.17
                0 0 1.01-.32 3.3 1.23
                .96-.27 1.98-.4 3-.4
                1.02 0 2.04.13 3 .4
                2.29-1.55 3.3-1.23 3.3-1.23
                .65 1.65.24 2.87.12 3.17
                .76.84 1.23 1.91 1.23 3.22
                0 4.61-2.81 5.63-5.49 5.92
                .43.37.82 1.1.82 2.22
                0 1.6-.01 2.89-.01 3.28
                0 .32.22.69.83.57
                C20.57 21.8 24 17.3 24 12
                24 5.37 18.63 0 12 0z
            "/>

        </svg>
    """

    # Tarjetas de estudiantes y repositorio (orden por filas)
    tarjetas = []

    for nombre, perfil in integrantes:
        usuario = perfil.rsplit("/", 1)[-1]
        tarjetas.append(f"""
            <article class="equipo-tarjeta">
                <div class="equipo-nombre">{nombre}</div>
                <div class="equipo-usuario">@{usuario}</div>
                <a class="github-perfil" href="{perfil}"
                   target="_blank" rel="noopener noreferrer"
                   aria-label="Ver perfil de GitHub de {nombre}">
                    {icono_github} Ver perfil
                </a>
            </article>
        """)

    tarjetas.append(f"""
        <article class="equipo-tarjeta equipo-repositorio">
            <div class="equipo-nombre">Repositorio del proyecto</div>
            <div class="equipo-usuario">Examen-Mineria</div>
            <a class="github-repositorio" href="{repositorio}"
               target="_blank" rel="noopener noreferrer">
                {icono_github} Ver repositorio
            </a>
        </article>
    """)

    tarjetas_html = "".join(tarjetas)

    datos = [
        ("Profesor", "Ronald Córdoba Vega"),
        ("Periodo académico", "III Cuatrimestre 2026"),
        ("Fecha de entrega", "09 de diciembre de 2026"),
        ("Dataset", "MD1_ST_estadsticaspoliciales2023_2024.xlsx"),
        ("Periodo analizado", "2023–2024"),
        ("Modelos utilizados", "Holt-Winters y SARIMA")
    ]

    datos_html = "".join(
        f'<div class="dato-academico"><span>{etiqueta}</span>'
        f'<strong>{valor}</strong></div>'
        for etiqueta, valor in datos
    )

    html = f"""
        <div class="portada-interior">
            <div class="portada-institucion">Colegio Universitario de Cartago</div>
            <div class="portada-carrera">Tecnologías de Información – Big Data</div>
            <h1>{TITULO}</h1>
            <p class="portada-subtitulo">Aplicación de la metodología CRISP-DM</p>
            <div class="portada-etiquetas">
                <span>BD-152</span><span>Minería de Datos I</span>
                <span>Examen Final</span><span>Grupo 4</span>
                <span>Series de tiempo</span>
            </div>
            <h2 class="equipo-titulo">Equipo de investigación</h2>
            <div class="equipo-grid">{tarjetas_html}</div>
            <div class="academico-grid">{datos_html}</div>
        </div>
    """

    portada.append(
        BeautifulSoup(html, "html.parser")
    )

    return portada


# ============================================================
# 8. BARRA DE HERRAMIENTAS
# ============================================================

def crear_controles(soup):

    controles = crear_elemento(
        soup,
        "div",
        "barra-controles"
    )

    botones = [
        ("alternar-indice", "Índice"),
        ("expandir-todo", "Expandir todo"),
        ("contraer-todo", "Contraer todo"),
        ("alternar-codigo", "Ocultar código"),
        ("volver-inicio", "Volver al inicio")
    ]

    for identificador, texto in botones:

        boton = soup.new_tag(
            "button",
            type="button",
            id=identificador
        )

        boton.string = texto

        controles.append(boton)

    return controles


# ============================================================
# 9. PIE DE PÁGINA
# ============================================================

def crear_pie(soup):

    pie = crear_elemento(
        soup,
        "footer",
        "pie-pagina"
    )

    html = """
        <p>
            Colegio Universitario de Cartago
        </p>

        <p>
            BD-152 · Minería de Datos I · Grupo 4
        </p>

        <p>
            Examen Final | III Cuatrimestre 2026
        </p>
    """

    pie.append(
        BeautifulSoup(html, "html.parser")
    )

    return pie


# ============================================================
# 10. INCORPORACIÓN DE CSS Y JAVASCRIPT
# ============================================================

def incorporar_recursos(soup):

    css = ARCHIVO_CSS.read_text(
        encoding="utf-8"
    )

    javascript = ARCHIVO_JS.read_text(
        encoding="utf-8"
    )

    # Incorporar CSS directamente en el HTML
    estilo = soup.new_tag("style")

    estilo["id"] = "estilos-personalizados"
    estilo.string = css

    soup.head.append(estilo)

    # Incorporar JavaScript directamente en el HTML
    script = soup.new_tag("script")

    script["id"] = "scripts-personalizados"
    script.string = javascript

    soup.body.append(script)


# ============================================================
# 11. VERIFICACIÓN DE RECURSOS EXTERNOS
# ============================================================

def revisar_recursos_externos(soup):

    recursos = []

    for etiqueta in soup.select(
        "script[src], img[src], link[href], iframe[src]"
    ):

        ruta = etiqueta.get("src") or etiqueta.get("href")

        if ruta and not ruta.startswith(("data:", "#")):

            recursos.append(ruta)

    if recursos:

        print("\nRecursos externos detectados:")

        for recurso in recursos:
            print(f"  - {recurso}")

        print(
            "\nSe debe verificar el funcionamiento "
            "sin conexión antes de entregar."
        )


# ============================================================
# 12. CONSTRUCCIÓN DEL INFORME
# ============================================================

def personalizar_html(soup):

    # Registrar elementos originales para verificar
    # que no se pierdan durante la transformación.

    cantidad_codigo = len(
        soup.select(".jp-CodeCell")
    )

    cantidad_resultados = len(
        soup.select(".jp-OutputArea-output")
    )

    cantidad_imagenes = len(
        soup.select("img")
    )

    cantidad_tablas = len(
        soup.select("table")
    )

    contenido, fases = organizar_contenido(soup)

    # Quitar la portada original duplicada, solo si se reconoce
    # el encabezado de contenido y los elementos previos esperados.
    introduccion = contenido.select_one(".introduccion")
    if introduccion:
        elementos = list(introduccion.find_all(recursive=False))
        inicio_tabla = next((i for i, e in enumerate(elementos)
            if e.name in ("h1", "h2", "h3")
            and texto_encabezado(e).casefold() == "contenido"), None)
        if inicio_tabla is not None:
            anteriores = elementos[:inicio_tabla]
            if (anteriores and all(e.name in ("h1", "h2", "h3", "h4", "p", "ul")
                    for e in anteriores)
                    and "Colegio Universitario de Cartago" in anteriores[0].get_text()):
                for elemento in anteriores:
                    elemento.decompose()

    portada = crear_portada(soup)
    indice = crear_indice(soup, fases)
    controles = crear_controles(soup)
    pie = crear_pie(soup)

    estructura = crear_elemento(
        soup,
        "div",
        "informe-contenedor"
    )

    panel = crear_elemento(
        soup,
        "div",
        "informe-panel"
    )

    panel.append(controles)
    panel.append(contenido)
    panel.append(pie)

    estructura.append(indice)
    estructura.append(panel)

    # Sustituir la distribución original de Jupyter
    soup.body.clear()

    soup.body.append(portada)
    soup.body.append(estructura)

    soup.html["lang"] = "es"

    if soup.title:
        soup.title.string = TITULO

    incorporar_recursos(soup)

    # --------------------------------------------------------
    # Verificar la conservación del contenido
    # --------------------------------------------------------

    verificaciones = [
        (
            "Celdas de código",
            cantidad_codigo,
            len(soup.select(".jp-CodeCell"))
        ),
        (
            "Resultados",
            cantidad_resultados,
            len(soup.select(".jp-OutputArea-output"))
        ),
        (
            "Imágenes",
            cantidad_imagenes,
            len(soup.select("img"))
        ),
        (
            "Tablas",
            cantidad_tablas,
            len(soup.select("table"))
        )
    ]

    print("\nVerificación del contenido:")

    for nombre, original, final in verificaciones:

        print(f"  {nombre}: {original} → {final}")

        if original != final:

            raise RuntimeError(
                f"No se conservó la cantidad de {nombre}."
            )

    print(f"\nFases organizadas: {len(fases)}")

    for fase in fases:
        print(f"  - {fase['titulo']}")

    revisar_recursos_externos(soup)

    return soup


# ============================================================
# 13. GUARDADO DEL HTML FINAL
# ============================================================

def guardar_html(soup):

    HTML_FINAL.write_text(
        str(soup),
        encoding="utf-8"
    )

    tamano = HTML_FINAL.stat().st_size / (1024 ** 2)

    print("\n" + "=" * 60)
    print("INFORME GENERADO CORRECTAMENTE")
    print("=" * 60)

    print(f"\nArchivo: {HTML_FINAL.name}")
    print(f"Ubicación: {HTML_FINAL}")
    print(f"Tamaño: {tamano:.2f} MB")


# ============================================================
# 14. EJECUCIÓN PRINCIPAL
# ============================================================

def main():

    print("=" * 60)
    print("PERSONALIZACIÓN DEL INFORME CRISP-DM")
    print("=" * 60)

    validar_archivos()

    print(f"\nHTML original: {HTML_ORIGINAL.name}")

    soup = cargar_html()

    informe = personalizar_html(soup)

    guardar_html(informe)


if __name__ == "__main__":

    main()
