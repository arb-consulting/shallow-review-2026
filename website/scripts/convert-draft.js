// Builds the site's data from:
//   ../draft-pipeline/data/taxonomy.yaml       parts, areas and agendas: names, descriptions, order
//   ../assemble-post/shallow-review-2026.md    each agenda's fields and outputs, and the text pages
//   ../draft-pipeline/data/data.db             extra fields for the papers CSV
//
// Usage: npm run convert [-- path/to/post.md]
//
// Writes src/data/generated/ and public/shallow-review-2026-papers.csv. Throws if the post has a line it doesn't
// recognise or doesn't match the taxonomy, so that changes are noticed rather than dropped.

const assert = require("assert");
const fs = require("fs");
const os = require("os");
const path = require("path");
const { DatabaseSync } = require("node:sqlite");
const yaml = require("js-yaml");

const SITE = path.join(__dirname, "..");
const POST = path.resolve(process.argv[2] || path.join(SITE, "../assemble-post/shallow-review-2026.md"));
const TAXONOMY = path.join(SITE, "../draft-pipeline/data/taxonomy.yaml");
const DB = path.join(SITE, "../draft-pipeline/data/data.db");
const CSV = path.join(SITE, "public/shallow-review-2026-papers.csv"); // linked from src/constants/app.ts
const OUT = path.join(SITE, "src/data/generated");

const HEADING = /^(#{1,3}) <span id="(\w+)"[^>]*>(.+)<\/span>$/;
const FIELD = /^\*\*([^*]+):\*\*\s*(.*)$/;
const OUTPUT = /^- \*\*\[(.+)\]\((http\S+)\)\*\*, \*(.+)\*, (\d{4}(?:-\d{2}){0,2})$/;
const SEE_ALSO = /\[([^\]]+)\]\(#(\w+)\)/g;

const post = fs.readFileSync(POST, "utf8");
const lines = post.split("\n").map((l) => l.trimEnd());

// --- Agenda content: from the post's first <span> heading to its closing sections ---

const bodyStart = lines.findIndex((l) => HEADING.test(l));
const bodyEnd = lines.findIndex((l, i) => i > bodyStart && /^# /.test(l) && !HEADING.test(l));
assert(bodyStart > 0 && bodyEnd > bodyStart, "Could not find the taxonomy in the post");

const entries = new Map(); // id -> {name, fields, papers}, for parts, areas and agendas alike
let entry;
for (const line of lines.slice(bodyStart, bodyEnd)) {
  let m;
  if ((m = line.match(HEADING))) {
    assert(!entries.has(m[2]), `Duplicate id in the post: ${m[2]}`);
    entries.set(m[2], (entry = { name: m[3], fields: {}, papers: [] }));
  } else if (line === "" || line === "---" || line.startsWith("![") || /^\*[^*].*\*$/.test(line)) {
    continue; // charts are left out of the site; descriptions come from the taxonomy
  } else if ((m = line.match(FIELD))) {
    entry.fields[m[1]] = m[2];
  } else if ((m = line.match(OUTPUT))) {
    entry.papers.push({ title: m[1], url: m[2], authors: m[3], date: m[4] });
  } else {
    throw new Error(`Unrecognised line under "${entry.name}": ${line}`);
  }
}

// --- Structure: from the taxonomy ---

const { taxonomy } = yaml.load(fs.readFileSync(TAXONOMY, "utf8"));
const flatten = (nodes) => nodes.flatMap((n) => [n, ...flatten(n.children || [])]);
const nodes = flatten(taxonomy);
assert.deepEqual(
  [...entries].map(([id, e]) => [id, e.name]),
  nodes.map((n) => [n.id, n.name]),
  "The post's headings don't match taxonomy.yaml: regenerate the post"
);

const slug = (text) => text.toLowerCase().replace(/ /g, "-");

function convertAgenda({ id, name }) {
  const { fields, papers } = entries.get(id);
  const take = (field) => {
    assert(fields[field], `"${name}" has no "${field}"`);
    return fields[field];
  };
  const seeAlso = [...take("See also").matchAll(SEE_ALSO)].map((m) => m[2]);
  assert(seeAlso.length > 0, `"${name}" has no readable see-also links`);
  for (const other of seeAlso) assert(entries.has(other), `"${name}" links to unknown #${other}`);
  return {
    id,
    name,
    summary: take("One-sentence summary"),
    theoryOfChange: take("Theory of change"),
    seeAlso,
    approach: slug(take("General approach")),
    targetCase: slug(take("Target case")),
    people: take("Some names").split(", "),
    critiques: take("Critiques"),
    papers,
  };
}

// Each part holds areas (with agendas) and, in some parts, agendas of its own. Runs of the
// latter become a group with no area, so that the order is kept.
const sections = taxonomy.map(({ id, name, description, children }) => {
  const groups = [];
  for (const child of children) {
    if (child.children) {
      const { id, name, description } = child;
      groups.push({ area: { id, name, description }, agendas: child.children.map(convertAgenda) });
    } else {
      if (!groups.length || groups.at(-1).area) groups.push({ agendas: [] });
      groups.at(-1).agendas.push(convertAgenda(child));
    }
  }
  return { id, name, description, groups };
});

// --- The text around the taxonomy, split on its "# " headings ---

const text = new Map(); // heading -> markdown
let heading = null;
for (const line of [...lines.slice(0, bodyStart), ...lines.slice(bodyEnd)]) {
  const m = line.match(/^# (.+)$/);
  if (m) text.set((heading = m[1]), []);
  else text.get(heading).push(line);
}
const getText = (prefix) => {
  const key = [...text.keys()].find((k) => k.startsWith(prefix));
  assert(key, `No "# ${prefix}…" section in the post`);
  return text.get(key).join("\n").trim();
};

// The title section is: authors, a "Website · Data · Repo" line, then the introduction.
// The link line is left out because the sidebar already has the data and repo links.
const [authors, linkBar, ...intro] = getText("Shallow review").split(/\n{2,}/);
assert(linkBar.startsWith("[**Website**]"), "The post's header has changed: update convert-draft.js");

const pages = {
  about: `${intro.join("\n\n")}\n\n## Authors\n\n${authors}`,
  editorial: getText("Editorial"),
  methods: `${getText("Methods")}\n\n## Other reviews and taxonomies\n\n${getText("Appendix")}`,
  inactive: getText("Agendas without public outputs"),
};

// --- Write ---

const GENERATED = "# GENERATED by scripts/convert-draft.js. Edit the draft and run `npm run convert` instead.\n\n";
const writeYaml = (name, data) =>
  fs.writeFileSync(path.join(OUT, name), GENERATED + yaml.dump(data, { lineWidth: 120, skipInvalid: true }));

fs.mkdirSync(OUT, { recursive: true });
writeYaml("sections.yaml", sections);
for (const [name, body] of Object.entries(pages)) fs.writeFileSync(path.join(OUT, `${name}.md`), body + "\n");

// --- The papers CSV ---

// Reads a copy, because opening the database in place can create files next to it
function loadEntries() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "shallow-review-"));
  for (const suffix of ["", "-wal"]) {
    if (fs.existsSync(DB + suffix)) fs.copyFileSync(DB + suffix, path.join(dir, `data.db${suffix}`));
  }
  const db = new DatabaseSync(path.join(dir, "data.db"));
  const rows = db.prepare("SELECT * FROM entries WHERE status = 'done'").all();
  db.close();
  fs.rmSync(dir, { recursive: true });
  return new Map(rows.map((r) => [r.url, { ...r, ...JSON.parse(r.classifier_output) }]));
}

const entriesByUrl = loadEntries();
const notInDatabase = [];
const rows = sections.flatMap((section) =>
  section.groups.flatMap(({ area, agendas }) =>
    agendas.flatMap((agenda) =>
      agenda.papers.map((paper) => {
        // Papers added by hand after the last pipeline run have no database entry, so their extra fields stay empty
        const details = entriesByUrl.get(paper.url);
        if (!details) notInDatabase.push(paper.url);
        return {
          title: paper.title,
          url: paper.url,
          authors: details?.authors.join("; ") || paper.authors,
          organizations: details?.author_organizations.join("; "),
          date: paper.date,
          sub_agenda: agenda.name,
          area: area?.name,
          section: section.name,
          general_approach: entries.get(agenda.id).fields["General approach"],
          target_case: entries.get(agenda.id).fields["Target case"],
          llm_summary: details?.summary,
          citations: details?.citation_count,
          lesswrong_karma: details?.lw_karma,
        };
      })
    )
  )
);

const csvCell = (value) => {
  const text = String(value ?? "").replace(/\s+/g, " ").trim();
  return /[",]/.test(text) ? `"${text.replace(/"/g, '""')}"` : text;
};
const csv = [Object.keys(rows[0]), ...rows.map(Object.values)].map((r) => r.map(csvCell).join(",")).join("\n");
fs.mkdirSync(path.dirname(CSV), { recursive: true });
fs.writeFileSync(CSV, "\ufeff" + csv + "\n"); // Excel needs the byte order mark to read accents

const agendas = sections.flatMap((s) => s.groups.flatMap((g) => g.agendas));
const papers = agendas.reduce((sum, a) => sum + a.papers.length, 0);
console.log(`${sections.length} parts, ${agendas.length} agendas, ${papers} outputs`);
if (notInDatabase.length) console.log(`Not in data.db (extra CSV fields left empty):\n  ${notInDatabase.join("\n  ")}`);
lines.forEach((l, i) => {
  if (l.includes("TODO")) console.log(`Still TODO at line ${i + 1}: ${l.slice(0, 80)}`);
});
