// Fails when a colour value is written outside src/theme/. Elsewhere the app uses
// tokens, such as var(--ink) in CSS and readCanvasPalette() on a canvas.
import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

// The CSS colour names. "transparent" and "currentColor" carry no colour of their own.
const names = `aliceblue antiquewhite aqua aquamarine azure beige bisque black
blanchedalmond blue blueviolet brown burlywood cadetblue chartreuse chocolate
coral cornflowerblue cornsilk crimson cyan darkblue darkcyan darkgoldenrod
darkgray darkgreen darkgrey darkkhaki darkmagenta darkolivegreen darkorange
darkorchid darkred darksalmon darkseagreen darkslateblue darkslategray
darkslategrey darkturquoise darkviolet deeppink deepskyblue dimgray dimgrey
dodgerblue firebrick floralwhite forestgreen fuchsia gainsboro ghostwhite gold
goldenrod gray green greenyellow grey honeydew hotpink indianred indigo ivory
khaki lavender lavenderblush lawngreen lemonchiffon lightblue lightcoral
lightcyan lightgoldenrodyellow lightgray lightgreen lightgrey lightpink
lightsalmon lightseagreen lightskyblue lightslategray lightslategrey
lightsteelblue lightyellow lime limegreen linen magenta maroon mediumaquamarine
mediumblue mediumorchid mediumpurple mediumseagreen mediumslateblue
mediumspringgreen mediumturquoise mediumvioletred midnightblue mintcream
mistyrose moccasin navajowhite navy oldlace olive olivedrab orange orangered
orchid palegoldenrod palegreen paleturquoise palevioletred papayawhip peachpuff
peru pink plum powderblue purple rebeccapurple red rosybrown royalblue
saddlebrown salmon sandybrown seagreen seashell sienna silver skyblue slateblue
slategray slategrey snow springgreen steelblue tan teal thistle tomato turquoise
violet wheat white whitesmoke yellow yellowgreen`
  .split(/\s+/)
  .join("|");
const name = `(?<![\\w.-])(?:${names})(?![\\w-])`;

const values = [
  /(?<![\w&])#(?:[0-9a-f]{8}|[0-9a-f]{6}|[0-9a-f]{3,4})(?![\w-])/gi,
  /(?<![\w-])(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|color)\(/gi,
];
// In a stylesheet a name counts inside a declaration. In code and HTML it counts
// as a whole string, after a border style, or after a colour property.
const inCss = [new RegExp(`(?<=:[^;{}]*)${name}(?=[^;{}]*[;}])`, "gi")];
const inCode = [
  new RegExp(`(?<=(["'\`]))(?:${names})(?=\\1)`, "gi"),
  new RegExp(`(?:solid|dashed|dotted)\\s+${name}`, "gi"),
  new RegExp(`(?:color|background|fill|stroke|border)\\s*:\\s*${name}`, "gi"),
  new RegExp(`color-mix\\([^"'\`\\n]*?${name}`, "gi"),
];

// Comments and CSS strings may mention a colour. Line breaks stay, for line numbers.
const blank = (text: string) => text.replace(/[^\n]/g, " ");

const files = [
  "index.html",
  ...readdirSync("src", { recursive: true, encoding: "utf8" })
    .filter((f) => /\.(tsx?|css)$/.test(f) && !f.startsWith("theme/"))
    .map((f) => join("src", f)),
];
const found: string[] = [];
for (const file of files) {
  const css = file.endsWith(".css");
  let text = readFileSync(file, "utf8").replace(/\/\*[\s\S]*?\*\//g, blank);
  text = css
    ? text.replace(/"[^"\n]*"|'[^'\n]*'/g, blank)
    : text.replace(/(?<![:"'`\\])\/\/.*|<!--[\s\S]*?-->/g, blank);
  for (const pattern of [...values, ...(css ? inCss : inCode)])
    for (const match of text.matchAll(pattern)) {
      const line = text.slice(0, match.index).split("\n").length;
      found.push(`${file}:${line}: ${match[0]}`);
    }
}
if (found.length) {
  console.error(
    "Colour values belong in src/theme/. Use a token instead:\n" +
      found.join("\n"),
  );
  process.exit(1);
}
console.log(files.length, "files hold no colour value outside src/theme/");
