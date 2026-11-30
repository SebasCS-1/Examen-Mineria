/* ============================================================
   INFORME FINAL - MINERÍA DE DATOS I
   Colegio Universitario de Cartago
   Grupo 4 - Series de tiempo
   Metodología CRISP-DM
   Archivo: scripts.js
   ============================================================ */

"use strict";

document.addEventListener("DOMContentLoaded", function () {

    /* ========================================================
       1. REFERENCIAS A LOS ELEMENTOS
       ======================================================== */

    const contenedor = document.querySelector(".informe-contenedor");
    const contenido = document.querySelector("#contenido-principal");
    const indice = document.querySelector("#indice-lateral");

    const btnIndice = document.getElementById("alternar-indice");
    const btnExpandir = document.getElementById("expandir-todo");
    const btnContraer = document.getElementById("contraer-todo");
    const btnCodigo = document.getElementById("alternar-codigo");
    const btnInicio = document.getElementById("volver-inicio");

    const fases = document.querySelectorAll(".fase");
    const apartados = document.querySelectorAll(".apartado");

    const enlacesIndice = document.querySelectorAll(
        '.indice-lateral a[href^="#"]'
    );

    let codigoVisible = true;

    if (!contenedor || !contenido || !indice) {
        console.error("No se encontró la estructura del informe.");
        return;
    }


    /* ========================================================
       2. CONFIGURACIÓN INICIAL
       ======================================================== */

    function inicializarInforme() {

        // Mantener las fases cerradas inicialmente
        fases.forEach(fase => {
            fase.open = false;
        });

        apartados.forEach(apartado => {
            apartado.open = false;
        });

        // Mantener los grupos del índice cerrados
        indice.querySelectorAll("details").forEach(grupo => {
            grupo.open = false;
        });

        // Mostrar el código Python por defecto
        document.body.classList.remove("codigo-oculto");

        actualizarBotones();
    }


    /* ========================================================
       3. ACTUALIZACIÓN DE LOS BOTONES
       ======================================================== */

    function actualizarBotones() {

        const indiceVisible = !contenedor.classList.contains(
            "indice-oculto"
        );

        if (btnIndice) {

            btnIndice.textContent = indiceVisible
                ? "Ocultar índice"
                : "Mostrar índice";

            btnIndice.setAttribute(
                "aria-expanded",
                String(indiceVisible)
            );
        }

        if (btnCodigo) {

            btnCodigo.textContent = codigoVisible
                ? "Ocultar código"
                : "Mostrar código";

            btnCodigo.setAttribute(
                "aria-pressed",
                String(!codigoVisible)
            );
        }
    }


    /* ========================================================
       4. MOSTRAR Y OCULTAR EL ÍNDICE
       ======================================================== */

    function alternarIndice() {

        contenedor.classList.toggle("indice-oculto");

        actualizarBotones();
    }

    btnIndice?.addEventListener(
        "click",
        alternarIndice
    );


    /* ========================================================
       5. EXPANDIR TODO EL ANÁLISIS
       ======================================================== */

    function expandirTodo() {

        contenido.querySelectorAll("details").forEach(elemento => {
            elemento.open = true;
        });

        indice.querySelectorAll("details").forEach(elemento => {
            elemento.open = true;
        });
    }

    btnExpandir?.addEventListener(
        "click",
        expandirTodo
    );


    /* ========================================================
       6. CONTRAER TODO EL ANÁLISIS
       ======================================================== */

    function contraerTodo() {

        contenido.querySelectorAll("details").forEach(elemento => {
            elemento.open = false;
        });

        indice.querySelectorAll("details").forEach(elemento => {
            elemento.open = false;
        });

        limpiarSeleccionIndice();
    }

    btnContraer?.addEventListener(
        "click",
        contraerTodo
    );


    /* ========================================================
       7. MOSTRAR Y OCULTAR EL CÓDIGO PYTHON
       ======================================================== */

    function alternarCodigo() {

        codigoVisible = !codigoVisible;

        document.body.classList.toggle(
            "codigo-oculto",
            !codigoVisible
        );

        actualizarBotones();
    }

    btnCodigo?.addEventListener(
        "click",
        alternarCodigo
    );


    /* ========================================================
       8. VOLVER AL INICIO
       ======================================================== */

    function volverInicio() {

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });
    }

    btnInicio?.addEventListener(
        "click",
        volverInicio
    );


    /* ========================================================
       9. ABRIR LOS DESPLEGABLES PADRES
       ======================================================== */

    function abrirPadres(elemento) {

        let actual = elemento;

        while (actual) {

            if (actual.tagName === "DETAILS") {
                actual.open = true;
            }

            actual = actual.parentElement;
        }
    }


    /* ========================================================
       10. SELECCIÓN DEL APARTADO EN EL ÍNDICE
       ======================================================== */

    function limpiarSeleccionIndice() {

        enlacesIndice.forEach(enlace => {

            enlace.classList.remove("activo");
            enlace.removeAttribute("aria-current");

        });
    }


    function seleccionarEnlace(identificador) {

        limpiarSeleccionIndice();

        enlacesIndice.forEach(enlace => {

            if (
                enlace.getAttribute("href") ===
                `#${identificador}`
            ) {

                enlace.classList.add("activo");

                enlace.setAttribute(
                    "aria-current",
                    "location"
                );

                abrirPadres(enlace);
            }
        });
    }


    /* ========================================================
       11. NAVEGACIÓN ENTRE FASES Y APARTADOS
       ======================================================== */

    function navegarApartado(
        identificador,
        actualizarURL = true
    ) {

        const destino = document.getElementById(
            identificador
        );

        if (!destino) {
            return;
        }

        // Abrir la fase y los apartados necesarios
        abrirPadres(destino);

        // Resaltar el apartado seleccionado
        seleccionarEnlace(identificador);

        // Actualizar la dirección del navegador
        if (actualizarURL) {

            try {

                history.replaceState(
                    null,
                    "",
                    `#${identificador}`
                );

            } catch (error) {

                console.warn(
                    "No se pudo actualizar la dirección.",
                    error
                );
            }
        }

        // Desplazar la pantalla hasta el apartado
        requestAnimationFrame(() => {

            destino.scrollIntoView({
                behavior: "smooth",
                block: "start"
            });

        });
    }


    /* ========================================================
       12. EVENTOS DE LOS ENLACES DEL ÍNDICE
       ======================================================== */

    enlacesIndice.forEach(enlace => {

        enlace.addEventListener("click", function (evento) {

            evento.preventDefault();

            const identificador = this
                .getAttribute("href")
                .substring(1);

            navegarApartado(identificador);

        });

    });


    /* ========================================================
       13. SINCRONIZACIÓN DE FASES CON EL ÍNDICE
       ======================================================== */

    fases.forEach(fase => {

        fase.addEventListener("toggle", function () {

            const enlace = Array.from(enlacesIndice).find(
                elemento =>
                    elemento.getAttribute("href") ===
                    `#${fase.id}`
            );

            if (!enlace) {
                return;
            }

            const grupo = enlace.closest(".indice-fase");

            if (grupo) {
                grupo.open = fase.open;
            }

        });

    });


    /* ========================================================
       14. SINCRONIZACIÓN DE SUBAPARTADOS
       ======================================================== */

    apartados.forEach(apartado => {

        apartado.addEventListener("toggle", function () {

            const enlace = Array.from(enlacesIndice).find(
                elemento =>
                    elemento.getAttribute("href") ===
                    `#${apartado.id}`
            );

            if (!enlace) {
                return;
            }

            if (apartado.open) {
                abrirPadres(enlace);
            }

        });

    });


    /* ========================================================
       15. TABLAS CON DESPLAZAMIENTO HORIZONTAL
       ======================================================== */

    function prepararTablas() {

        contenido.querySelectorAll("table").forEach(tabla => {

            // Evitar duplicar contenedores
            if (
                tabla.parentElement.classList.contains(
                    "tabla-contenedor"
                )
            ) {
                return;
            }

            const contenedorTabla = document.createElement(
                "div"
            );

            contenedorTabla.className = "tabla-contenedor";

            tabla.parentNode.insertBefore(
                contenedorTabla,
                tabla
            );

            contenedorTabla.appendChild(tabla);

        });
    }


    /* ========================================================
       16. PREPARACIÓN DE GRÁFICAS E IMÁGENES
       ======================================================== */

    function prepararImagenes() {

        contenido.querySelectorAll("img").forEach(imagen => {

            imagen.setAttribute("loading", "lazy");

            if (!imagen.hasAttribute("alt")) {

                imagen.setAttribute(
                    "alt",
                    "Gráfica del análisis de datos"
                );
            }

        });
    }


    /* ========================================================
       17. NAVEGACIÓN MEDIANTE URL
       ======================================================== */

    function revisarURL() {

        if (!window.location.hash) {
            return;
        }

        try {

            const identificador = decodeURIComponent(
                window.location.hash.substring(1)
            );

            navegarApartado(
                identificador,
                false
            );

        } catch (error) {

            console.warn(
                "No se pudo interpretar el enlace.",
                error
            );
        }
    }

    window.addEventListener(
        "hashchange",
        revisarURL
    );


    /* ========================================================
       18. PREPARACIÓN PARA IMPRESIÓN
       ======================================================== */

    let estadoImpresion = [];


    window.addEventListener("beforeprint", function () {

        estadoImpresion = Array.from(
            contenido.querySelectorAll("details")
        ).map(elemento => ({

            elemento: elemento,
            abierto: elemento.open

        }));

        estadoImpresion.forEach(registro => {

            registro.elemento.open = true;

        });

    });


    window.addEventListener("afterprint", function () {

        estadoImpresion.forEach(registro => {

            registro.elemento.open = registro.abierto;

        });

        estadoImpresion = [];

    });


    /* ========================================================
       19. INICIALIZACIÓN DEL INFORME
       ======================================================== */

    inicializarInforme();

    prepararTablas();

    prepararImagenes();

    revisarURL();

    console.info(
        "Informe CRISP-DM inicializado correctamente."
    );

    console.info(
        `Fases disponibles: ${fases.length}`
    );

    console.info(
        `Apartados disponibles: ${apartados.length}`
    );

});


/* ============================================================
   FIN DEL ARCHIVO JAVASCRIPT
   ============================================================ */