"""Typeset exact expressions in the imported-source records for the reader."""
import re

FORMULAS = {
    '1x1': r'1\times1', '2x2': r'2\times2',
    'C_hat^2 = ell^2 I': r'\widehat C^2=\ell^2 I',
    'P_+ = (I + C_hat/ell)/2': r'P_+=(I+\widehat C/\ell)/2',
    'P_S': 'P_S',
    'span{u, R^T u / sigma}': r'\operatorname{span}\{u,R^\top u/\sigma\}',
    'A^2 + R R^T = ell^2 I': r'A^2+RR^\top=\ell^2 I',
    'A R = -R B': 'AR=-RB',
    'E_{nu_{A,B}}[tau_B] = (int h dmu) / cap(A,B)':
        r'\mathbb E_{\nu_{A,B}}[\tau_B]=(\int h\,d\mu)/\operatorname{cap}(A,B)',
    'nu_{A,B} = e_{A,B} / cap(A,B)': r'\nu_{A,B}=e_{A,B}/\operatorname{cap}(A,B)',
    'D_{eps,V}(f)': r'\mathcal D_{\varepsilon,V}(f)',
    'e_{A,B}': 'e_{A,B}',
    'e^{-U/eps - V} dvol': r'e^{-U/\varepsilon-V}\,d\mathrm{vol}',
    'D_{eps,V}(h, u) = eps int grad h . grad u e^{-U/eps - V} dvol':
        r'\mathcal D_{\varepsilon,V}(h,u)=\varepsilon\int\nabla h\cdot\nabla u\,e^{-U/\varepsilon-V}\,d\mathrm{vol}',
    'int h e^{-U/eps - V} dvol':r'\int h\,e^{-U/\varepsilon-V}\,d\mathrm{vol}',
    'Z_{eps,V}':r'Z_{\varepsilon,V}',
    '-L_{eps,V} u = 1':r'-L_{\varepsilon,V}u=1',
    'B^c':'B^c', 'nu_{A,B}':r'\nu_{A,B}', 'partial A':r'\partial A',
    'E_{nu_{A,B}} tau_B':r'\mathbb E_{\nu_{A,B}}\tau_B',
    'p(alpha) = 1':r'p(\alpha)=1', '1 + O(e^{-c/h})':r'1+O(e^{-c/h})',
    '-L_{eps,0}':r'-L_{\varepsilon,0}',
    'kappa exp(-Delta E / eps)':r'\kappa\exp(-\Delta E/\varepsilon)',
    'Delta_{phi,h}^{(0)} = -h^2 Delta + |nabla phi|^2 - h Delta phi':
        r'\Delta_{\phi,h}^{(0)}=-h^2\Delta+|\nabla\phi|^2-h\Delta\phi',
    '2 S': '2S', 'S = phi(saddle) - phi(min)':r'S=\phi(\text{saddle})-\phi(\text{min})',
    'eps(-L_{eps,0})':r'\varepsilon(-L_{\varepsilon,0})',
    'e^{-E/(2 eps)}':r'e^{-E/(2\varepsilon)}',
    'Delta_{phi,h}^{(0)}':r'\Delta_{\phi,h}^{(0)}',
    'phi = E/2':r'\phi=E/2', 'h = eps':r'h=\varepsilon',
    '2 S = Delta E':r'2S=\Delta E',
    '|lambda_-(H_s)|/(2 pi) sqrt(det H_m / |det H_s|)':
        r'\frac{|\lambda_-(H_s)|}{2\pi}\sqrt{\frac{\det H_m}{|\det H_s|}}',
    'T^6/S^1':r'\mathbb T^6/S^1', 'E = -6':'E=-6', 'det H_m = 9':r'\det H_m=9',
    '-6 + Delta E':r'-6+\Delta E','G(10,2)':'G(10,2)',
}
PATTERN = re.compile('|'.join(map(re.escape, sorted(FORMULAS, key=len, reverse=True))))


def typeset(text, statements):
    # Resolve cross-references against the same numbering as the manuscript.
    text = text.replace('Theorem thm:time', statements['thm:time'][1])
    census = statements['thm:six-census'][1]
    text = text.replace('Appendix A (Theorem thm:six-census)', census)
    text = text.replace('Eyring--Kramers', 'Eyring–Kramers')
    text = text.replace('block R', r'block \(R\)')
    return PATTERN.sub(lambda m: r'\('+FORMULAS[m[0]]+r'\)', text)
