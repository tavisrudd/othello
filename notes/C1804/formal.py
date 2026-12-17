"""Read published claims and source text for the conference-noise reader.

This extracts the signatures as printed, without elaborating or verifying them.
The parser is specific to the declaration style of these two claim rows.
"""
import json
import re
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[2] / 'papers/conference-noise-metastability/lean'
SOURCE = 'https://github.com/tavisrudd/conference-noise-metastability/blob/10e8735525316909377218b90db103b51f65d2e5/lean/'
SECTIONS = {
    'thm:graph': (
        'complete',
        'The energy minimum is −15. Up to a common phase, the ground states '
        'form six binary vertices joined by thirty open arcs, two per pair.',
        ('groundStateLocus_decomposition', 'arcIndex_card', 'arcPoint_unique',
         'groundState_onCircle', 'phaseEnergy_eq_neg_fifteen_iff',
         'neg_fifteen_le_phaseEnergy'),
    ),
    'thm:bridge': (
        'fragment',
        'Lean covers the switched matrix identities for all thirty ordered '
        'pairs in the ten-oscillator system. The Hessian identification and '
        'the eigenvalues with their multiplicities remain paper proofs.',
        ('switchedCoupling_cos_two_mul_sq', 'switchedCoupling_mul_self',
         'cutGramMatrix_sq', 'cutGram_trace'),
    ),
}


def extract():
    """Return a display record for every requested claim and its direct declarations."""
    manifest = json.loads((PACKAGE / 'verification/claims.json').read_text(encoding='utf-8'))
    rows = {r['manuscript_label']: r for r in manifest['claims']}
    prefix = manifest['terminal_namespace'] + '.'
    names = {n for label in SECTIONS for n in rows[label]['declarations']}
    found = {}
    for module in manifest['reviewer_modules']:
        path = module.replace('.', '/') + '.lean'
        text = (PACKAGE / path).read_text(encoding='utf-8')
        for match in re.finditer(r'^theorem (\w+)\b[^\n]*(?:\n[ \t][^\n]*)*', text, re.M):
            name = match[1]
            full = prefix + name
            if full not in names:
                continue
            # These modules use column-zero doc comments and commands between
            # proofs. Preserve indented proof lines including blank lines.
            end = re.search(r'^\S', text[match.end():], re.M)
            stop = match.end() + end.start() if end else len(text)
            signature, sep, proof = text[match.start():stop].partition(':=')
            if not sep or full in found:
                raise ValueError(f'Cannot uniquely extract signature for {full}')
            line = text.count('\n', 0, match.start()) + 1
            found[full] = dict(name=name, signature=signature.rstrip(), proof=proof.strip(),
                               url=f'{SOURCE}{path}#L{line}')
    if names - found.keys():
        raise ValueError(f'Missing source declarations: {sorted(names - found.keys())}')
    result = {}
    for label, (coverage, scope, first) in SECTIONS.items():
        row = rows[label]
        if row['coverage'] != coverage:
            raise ValueError(f'Review scope for {label} after coverage change')
        ordered = dict.fromkeys([prefix + name for name in first] + row['declarations'])
        if ordered.keys() != set(row['declarations']):
            raise ValueError(f'Review featured declarations for {label}')
        record = {k: row[k] for k in ('objects', 'hypotheses', 'conclusion', 'cautions')}
        result[label] = dict(coverage=coverage, scope=scope, record=record,
                             declarations=[found[n] for n in ordered])
    return result
