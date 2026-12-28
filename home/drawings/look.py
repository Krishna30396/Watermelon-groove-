# Card 1, "We look": a calm eye through a magnifying glass. The rim and glass quietly use watermelon colours. Writes look.svg (transparent).
import math, os
ink='#2A1512'
eye='M-172 26C-112 -26 -40 -50 30 -47C100 -44 150 -18 184 8C138 62 66 90 -8 88C-82 86 -136 62 -172 26Z'
fl=''.join(f'M{8+math.cos(a)*46:.1f} {8+math.sin(a)*46:.1f}L{8+math.cos(a)*(60+8*(k%2)):.1f} {8+math.sin(a)*(60+8*(k%2)):.1f}' for k in range(24) for a in[(k+.5)*2*math.pi/24])
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 130 800 870">
<defs><clipPath id="g"><circle r="246"/></clipPath><clipPath id="r"><circle r="282"/></clipPath><clipPath id="e"><path d="{eye}"/></clipPath></defs>
<g transform="translate(386 548) scale(1.19)">
<g transform="rotate(48)"><path d="M262 -22H322V22H262Z" fill="#E2EAD3"/><path d="M262 4H322V22H262Z" fill="#B9C6A4"/>
<path d="M316 -34H336Q346 -44 372 -44H760V44H372Q346 44 336 34H316Z" fill="#ED757E"/><path d="M316 12H760V44H372Q346 44 336 34H316Z" fill="#B93A47"/><path d="M380 -26H700" stroke="#F8C1C3" stroke-width="9" stroke-linecap="round"/></g>
<circle r="282" fill="#4F6B46"/><g clip-path="url(#r)"><circle cx="-24" cy="-26" r="282" fill="#809761"/></g><circle r="256" fill="#E2EAD3"/><circle r="246" fill="#F6B7B4"/>
<g clip-path="url(#g)">
<path d="M-260 -260H260V-150C160 -178 40 -186 -60 -170C-150 -156 -210 -120 -260 -60Z" fill="#FBD0CB"/>
<path d="M260 -40C236 60 150 150 10 168C-90 180 -190 150 -260 90V260H260Z" fill="#EFA19F"/>
<path d="M-184 22C-130 -62 -46 -100 40 -92C116 -84 168 -44 196 6C150 -20 100 -46 30 -50C-42 -54 -114 -28 -184 22Z" fill="#EC9A99"/><path d="M-150 -26C-100 -76 -34 -98 40 -92C82 -88 116 -74 144 -54C108 -66 70 -76 30 -78C-34 -82 -96 -62 -150 -26Z" fill="#F4B0AC"/>
<path d="M-172 -8C-120 -76 -40 -106 41 -98C108 -92 158 -60 186 -22" fill="none" stroke="{ink}" stroke-width="4.5" stroke-linecap="round"/>
<path d="M-146 -124C-92 -170 -14 -186 62 -174C112 -166 154 -148 184 -118C138 -138 92 -146 42 -149C-28 -153 -88 -146 -146 -124Z" fill="#6B2C24"/>
<path d="{eye}" fill="#FFF9F3"/>
<g clip-path="url(#e)"><path d="M-172 26C-150 36 -138 44 -120 62L-190 70Z" fill="#F0A3A2"/>
<circle cx="8" cy="8" r="80" fill="#22372B"/><circle cx="8" cy="8" r="72" fill="#4F7A5A"/><path d="M-62 24A72 72 0 0 0 78 24A92 92 0 0 1 -62 24Z" fill="#7DA574"/><path d="{fl}" stroke="#9CBF8B" stroke-width="3" stroke-linecap="round"/><circle cx="8" cy="8" r="35" fill="#0E1512"/>
<path d="M-172 26C-112 -26 -40 -50 30 -47C100 -44 150 -18 184 8C148 10 96 -16 28 -20C-44 -24 -112 0 -172 26Z" fill="{ink}" opacity=".26"/>
<path d="M-30 -20L-4 -26L0 -2L-26 4Z" fill="#FFF9F3"/><circle cx="34" cy="36" r="7" fill="#FFF9F3" opacity=".85"/></g>
<path d="M-184 34C-122 -32 -44 -61 30 -58C108 -55 166 -34 212 -14C196 0 180 6 166 2C128 -20 88 -34 30 -37C-42 -41 -112 -16 -184 34Z" fill="{ink}"/>
<path d="M-150 48C-110 76 -60 90 -8 91C62 92 124 68 164 32" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/><path d="M-96 116C-40 132 40 130 100 104" fill="none" stroke="#C96A6C" stroke-width="4" stroke-linecap="round"/>
</g>
<path d="M-216 -72A228 228 0 0 1 -146 -175L-134 -160A208 208 0 0 0 -197 -66Z" fill="#fff" opacity=".7"/><path d="M-222 -40A226 226 0 0 0 -224 -18L-204 -16A206 206 0 0 1 -202 -36Z" fill="#fff" opacity=".7"/>
</g></svg>'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'look.svg'),'w',encoding='utf8').write(svg)
