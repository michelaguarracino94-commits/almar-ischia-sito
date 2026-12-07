// Inner pages: the Gulf drawn faintly behind the page titles, and the route maps of the destination pages.
import { drawGulf, drawRoute } from "/js/gulfmap.js";

const lang = document.body.dataset.lang === "it" ? "it" : "en";
for (const svg of document.querySelectorAll(".intro-gulf")) drawGulf(svg);

const routes = [...document.querySelectorAll("svg[data-route]")];
const draw = () => routes.forEach((svg) => drawRoute(svg, svg.dataset.route, { lang }));
draw();
let w = innerWidth;
addEventListener("resize", () => { if (Math.abs(innerWidth - w) > 40) { w = innerWidth; draw(); } });
