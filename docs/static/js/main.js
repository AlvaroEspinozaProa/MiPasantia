// Muestra el nombre del archivo elegido antes de enviar una publicación.
document.querySelectorAll('input[type="file"]').forEach((input) => {
    input.addEventListener("change", () => {
        const ayuda = input.closest("label")?.querySelector("small");
        if (ayuda && input.files[0]) {
            ayuda.textContent = "Archivo seleccionado: " + input.files[0].name;
        }
    });
});

// En pantallas pequeñas el menú se puede desplegar sin perder acceso si falla JavaScript.
const menu = document.querySelector(".menu-toggle");
const navegacion = document.getElementById("navegacion-principal");
if (menu && navegacion) {
    document.documentElement.classList.add("menu-disponible");
    const cerrarMenu = () => menu.setAttribute("aria-expanded", "false");
    menu.addEventListener("click", () => {
        menu.setAttribute("aria-expanded", String(menu.getAttribute("aria-expanded") !== "true"));
    });
    document.addEventListener("keydown", (evento) => {
        if (evento.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
            cerrarMenu();
            menu.focus();
        }
    });
    window.matchMedia("(min-width: 761px)").addEventListener("change", cerrarMenu);
}
