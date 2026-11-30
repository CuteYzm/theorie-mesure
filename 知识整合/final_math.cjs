const fs = require('node:fs');
const katex = require(process.argv[2] || 'katex');

function escapeHtml(text) {
  return text.replace(/[&<>]/g, character => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[character]);
}

function math(source, displayMode) {
  const markup = katex.renderToString(source.trim(), {
    displayMode,
    output: 'mathml',
    throwOnError: true,
    macros: {
      '\\PP': '\\mathbb{P}',
      '\\EE': '\\mathbb{E}',
      '\\RR': '\\mathbb{R}',
      '\\NN': '\\mathbb{N}',
      '\\ind': '\\mathbf{1}',
      '\\Var': '\\operatorname{Var}',
      '\\Cov': '\\operatorname{Cov}',
    },
  });
  // Draw \boxed with CSS on a MathML row so the border scales with its formula.
  return markup.replace(/<menclose notation="box">([\s\S]*?)<\/menclose>/g, '<mrow class="final-math-frame">$1</mrow>');
}

function inline(text) {
  return text.split(/\$([^$\r\n]+)\$/).map((part, index) => {
    if (index % 2) return math(part, false);
    if (part.includes('$')) throw new Error('Unclosed inline math: ' + part);
    return escapeHtml(part)
      .replace(/\*\*([^*\r\n]+)\*\*/g, '<strong>$1</strong>')
      .replace(/==([^=\r\n]+)==/g, '<strong class="final-source-emphasis">$1</strong>');
  }).join('');
}

function prose(text) {
  return text.trim().split(/\n\s*\n/).filter(Boolean).map(paragraph => {
    const lines = paragraph.split('\n').map(line => line.trim()).filter(Boolean);
    if (lines.every(line => /^\d+\. /.test(line))) {
      const start = Number(lines[0].split('.', 1)[0]);
      const opening = start === 1 ? '<ol>' : '<ol start="' + start + '">';
      return opening + lines.map(line => '<li>' + inline(line.replace(/^\d+\. /, '')) + '</li>').join('') + '</ol>';
    }
    return '<p>' + inline(lines.join(' ')) + '</p>';
  }).join('');
}

const entries = JSON.parse(fs.readFileSync(0, 'utf8'));
for (const [key, body] of Object.entries(entries)) {
  try {
    entries[key] = body.split(/\$\$([\s\S]+?)\$\$/).map((part, index) => index % 2
      ? '<div class="final-equation">' + math(part, true) + '</div>'
      : prose(part)).join('');
  } catch (error) {
    throw new Error(key + ': ' + error.message);
  }
}
process.stdout.write(JSON.stringify(entries));
