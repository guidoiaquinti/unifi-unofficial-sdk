// Print the public API of an unpacked npm package as JSON: {symbol: [signature, breaks when added]}.
// Usage: node typescript.mjs <path to the typescript module> <package directory>
// It only parses the declaration files, so it never runs the package.
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [, , compiler, directory] = process.argv;
const { default: ts } = await import(pathToFileURL(compiler).href);
const found = {};
const add = (name, signature) => (found[name] = [signature.replace(/\s+/g, " ").trim(), false]);
const has = (node, kind) => node.modifiers?.some((modifier) => modifier.kind === kind) ?? false;

const files = new Map();
function parse(path) {
  if (!files.has(path)) {
    files.set(path, ts.createSourceFile(path, readFileSync(path, "utf8"), ts.ScriptTarget.Latest, true));
  }
  return files.get(path);
}

/** The exported declarations of a module, by name. */
function exportsOf(path) {
  const result = new Map();
  const local = new Map();
  for (const statement of parse(path).statements) {
    const declared = ts.isVariableStatement(statement) ? statement.declarationList.declarations : [statement];
    for (const node of declared) if (node.name) push(local, node.name.text, node);
    if (has(statement, ts.SyntaxKind.ExportKeyword)) {
      for (const node of declared) push(result, node.name.text, node);
    }
  }
  for (const statement of parse(path).statements) {
    if (!ts.isExportDeclaration(statement)) continue;
    const from = statement.moduleSpecifier?.text;
    if (from !== undefined && !from.startsWith(".")) throw new Error(`${path}: cannot follow the export of ${from}`);
    const source = from ? exportsOf(resolve(dirname(path), from.replace(/\.js$/, ".d.ts"))) : local;
    if (!statement.exportClause) for (const [name, nodes] of source) result.set(name, nodes);
    else for (const item of statement.exportClause.elements) {
      const nodes = source.get((item.propertyName ?? item.name).text);
      if (nodes) result.set(item.name.text, nodes);
    }
  }
  return result;
}

function push(map, name, node) {
  map.set(name, [...(map.get(name) ?? []), node]);
}

/** The text of a node without its comments. */
function text(node) {
  return node ? node.getText().replace(/\/\*[\s\S]*?\*\//g, "") : "";
}

function call(node) {
  const generics = node.typeParameters?.map(text).join(", ") ?? "";
  const parameters = node.parameters.map((parameter) => {
    const optional = parameter.questionToken ? "?" : "";
    return `${text(parameter.dotDotDotToken)}${optional}${text(parameter.type)}`;
  });
  return `<${generics}>(${parameters.join(", ")}) => ${text(node.type)}`;
}

function members(name, node) {
  for (const member of node.members) {
    const hidden = has(member, ts.SyntaxKind.PrivateKeyword) || (member.name && ts.isPrivateIdentifier(member.name));
    if (hidden) continue;
    const isStatic = has(member, ts.SyntaxKind.StaticKeyword) ? "static " : "";
    const label = member.name ? text(member.name) : ts.SyntaxKind[member.kind];
    const optional = member.questionToken ? "?" : "";
    const readonly = has(member, ts.SyntaxKind.ReadonlyKeyword) ? "readonly " : "";
    const type = member.parameters ? call(member) : readonly + text(member.type);
    add(`${name}.${isStatic}${label}`, `${optional}${type}`);
  }
}

function describe(name, node) {
  const heritage = node.heritageClauses?.map(text).join(" ") ?? "";
  const generics = node.typeParameters?.map(text).join(", ") ?? "";
  if (ts.isInterfaceDeclaration(node) || ts.isClassDeclaration(node)) {
    const kind = ts.isClassDeclaration(node) ? "class" : "interface";
    add(name, `${kind}<${generics}> ${heritage}`);
    members(name, node);
  } else if (ts.isTypeAliasDeclaration(node) && ts.isUnionTypeNode(node.type)) {
    add(name, `union<${generics}>`);
    for (const option of node.type.types) add(`${name} | ${text(option)}`, "");
  } else if (ts.isTypeAliasDeclaration(node)) {
    add(name, `type<${generics}> ${text(node.type)}`);
  } else if (ts.isFunctionDeclaration(node)) {
    add(name, `function ${call(node)}`);
  } else if (ts.isVariableDeclaration(node)) {
    add(name, `const ${text(node.type)}`);
  } else {
    throw new Error(`${name}: cannot describe ${ts.SyntaxKind[node.kind]}`);
  }
}

const { exports: entries } = JSON.parse(readFileSync(resolve(directory, "package.json"), "utf8"));
for (const [entry, target] of Object.entries(entries)) {
  add(entry, "module");
  for (const [name, nodes] of exportsOf(resolve(directory, target.replace(/\.js$/, ".d.ts")))) {
    for (const node of nodes) describe(`${entry.slice(2)}.${name}`, node);
  }
}
process.stdout.write(JSON.stringify(found));
