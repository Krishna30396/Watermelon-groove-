// "You see it": one round 3D object that keeps changing with the scroll: hand mirror, 3D scan, cup of tea, stop button.
// It is a single formula (a vessel with a height, a filling and a rim), so nothing is swapped or cut. No background, no downloads.
const VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}';
const FS = `precision highp float;
uniform vec2 mid;uniform float rad,th,roll,H,b,L,w,D,press,S,hm,hc,dark,tea,pink,swirl,pic,shade,rip,cer;uniform sampler2D tex;uniform vec3 bg;
float sq(vec2 v){return dot(v,v);}
float smin(float a,float c,float k){float h=max(k-abs(a-c),0.)/k;return min(a,c)-h*h*k*.25;}
float trap(vec2 p,float r1,float r2,float he){vec2 k1=vec2(r2,he),k2=vec2(r2-r1,2.*he),ca=vec2(p.x-min(p.x,p.y<0.?r1:r2),abs(p.y)-he),cb=p-k1+k2*clamp(dot(k1-p,k2)/sq(k2),0.,1.);return (cb.x<0.&&ca.y<0.?-1.:1.)*sqrt(min(sq(ca),sq(cb)));}
vec3 loc(vec3 q){float c=cos(th),s=sin(th);return vec3(q.x,q.y*s+q.z*c,-q.y*c+q.z*s);}
float id;
float map(vec3 v){vec3 l=loc(v);vec2 q=vec2(length(l.xz),l.y);
 float outer=trap(q+vec2(0,H*.5),b-.04,.96,max(H*.5-.03,.01))-.04;
 float inner=trap(q+vec2(0,H*.5-.05),b-w-.03,1.-w-.03,H*.5+.02)-.03;
 float body=max(outer,-max(inner,L-q.y));
 body=smin(body,length(q-vec2(1.-w*.5,-.01))-w*.52,.03);
 float d=body;id=(inner<.02&&q.y<L+.03&&q.y>L-.05)?1.:0.;
 if(D>.004){vec2 e=vec2(1.-w-.015,D),z=q-vec2(0,L-press);float k0=length(z/e),k1=length(z/(e*e));float dm=k0*(k0-1.)/max(k1,.001);dm=max(dm,-z.y-.10);if(dm<d){d=dm;id=2.;}}
 if(S>.62){float y=q.y+H+.03-.12*pow(q.x/S,2.);vec2 z=vec2(q.x-S+.04,abs(y)-.012);float sc=(length(max(z,0.))+min(max(z.x,z.y),0.)-.04)*.86;if(sc<d){d=sc;id=3.;}}
 if(hc>.01){vec3 h=vec3(l.x-.93,(l.y+H*.46)*.92,l.z);float t=length(vec2(length(h.xy)-.33*hc,h.z))-.088*hc;t=max(t,-outer);float m=smin(d,t,.07);if(m<d-.0005&&id!=1.){id=0.;}d=m;}
 if(hm>.01){float c=cos(roll),s=sin(roll);vec2 z=vec2(c*l.x-s*l.z,s*l.x+c*l.z);float u=clamp((z.y-.98)/hm,0.,1.);float t=length(vec3(z.x,l.y+.03,z.y-.98-u*hm))-mix(.085,.135,u*u);float m=smin(d,t,.12);if(m<d-.0005)id=0.;d=m;}
 return d;}
vec3 nor(vec3 p){vec2 e=vec2(.0022,0);float d=map(p);return normalize(vec3(map(p+e.xyy)-map(p-e.xyy),map(p+e.yxy)-map(p-e.yxy),map(p+e.yyx)-map(p-e.yyx)));}
float box(vec3 r,vec3 d,vec2 s,float bl){float z=dot(r,d);if(z<.05)return 0.;vec3 v=normalize(cross(vec3(0,1,0),d));vec2 q=vec2(dot(r,v),dot(r,cross(d,v)))/z;vec2 e=smoothstep(s+bl,s-bl,abs(q));return e.x*e.y;}
vec3 glaze(vec3 n,vec3 base,vec3 low,float ao,float gl){float k=dot(n,normalize(vec3(-.5,.8,.6)))*.5+.5,f=dot(n,normalize(vec3(.8,.1,.5)))*.5+.5;float d=clamp(k*k*.85+f*.25,0.,1.)*mix(.55,1.,ao);vec3 c=mix(low,base,smoothstep(.08,.82,d));
 vec3 r=reflect(vec3(0,0,-1),n);float hi=box(r,normalize(vec3(-.55,.66,.55)),vec2(.36,.42),.07)*.85+box(r,normalize(vec3(.9,.2,.4)),vec2(.09,.6),.07)*.5;c+=pow(1.-max(n.z,0.),4.)*.18;return mix(c,vec3(1),clamp(hi*gl*mix(.5,1.,ao),0.,1.));}
void main(){vec2 uv=(gl_FragCoord.xy-mid)/rad;vec3 ro=vec3(0,0,7),rd=normalize(vec3(uv,-7.));vec4 o=vec4(0);
 // soft shadow on an unseen table
 if(shade>.01){vec3 a=vec3(0,sin(th),cos(th));float t=(-H-.12-dot(ro,a))/dot(rd,a);vec3 l=loc(ro+rd*t);float r=length(l.xz-vec2(.14,.10));float k=shade*.34*(1.-smoothstep(S*.72,S*1.38,r));
  float rg=rip>0.&&rip<1.?(1.-rip)*.55*smoothstep(.05,.0,abs(r-S-rip*1.5)):0.;o=vec4(vec3(.36,.22,.15)*k,k);o=mix(o,vec4(vec3(.93,.46,.49),1),rg);}
 float R=hm>.01?1.35+hm:max(1.45,S+.75);if(length(uv-(hm>.01?vec2(sin(roll),-cos(roll))*hm*.5:vec2(0)))<R){float t=4.4,md=9.,mt=t;bool hit=false;
  for(int i=0;i<84;i++){float d=map(ro+rd*t);if(d<md){md=d;mt=t;}if(d<.0012){hit=true;mt=t;break;}t+=d*.9;if(t>9.6)break;}
  float al=hit?1.:1.-smoothstep(0.,1.6/rad,md);
  if(al>.01){vec3 p=ro+rd*mt;map(p);float m=id;vec3 n=nor(p),l=loc(p);float ao=0.;for(int i=1;i<5;i++){float h=float(i)*.075;ao+=(h-map(p+n*h))/h;}ao=clamp(1.-ao*.26,0.,1.);
   vec3 rim=mix(mix(mix(vec3(.86,.74,.58),vec3(.95,.97,.96),dark),vec3(1.,.985,.96),cer),vec3(1.,.965,.93),pink),low=mix(mix(vec3(.55,.38,.24),vec3(.55,.68,.70),dark),vec3(.78,.64,.55),cer);vec3 c;
   float q=length(l.xz);
   if(m>.5&&m<1.5){ // the filling: mirror glass, then the scan, then tea
    float e=q/(1.-w);vec2 g=l.xz*vec2(1,-1);float s=swirl*(1.-e*.75);g=mat2(cos(s),-sin(s),sin(s),cos(s))*g;
    vec3 glass=mix(vec3(.93,.97,.97),vec3(.70,.82,.85),clamp(.5+.5*(l.z*.8+l.x*.3),0.,1.));glass+=.10*smoothstep(.10,.06,abs(l.x*.7-l.z*.7+.42)-.07)+.07*smoothstep(.04,.02,abs(l.x*.7-l.z*.7+.12)-.02);
    vec3 scr=mix(vec3(.10,.27,.32),vec3(.03,.13,.17),smoothstep(0.,1.,e));c=mix(glass,scr,dark);
    vec4 x=texture2D(tex,clamp(g/1.02*.5+.5,0.,1.));vec4 y=x;if(dark>.01)y+=(texture2D(tex,clamp(g/1.02*.5+.512,0.,1.))+texture2D(tex,clamp(g/1.02*.5+.488,0.,1.)))*.16*dark;c=c*(1.-min(y.a,1.)*pic)+y.rgb*pic;
    vec3 br=mix(vec3(.86,.55,.27),vec3(.60,.30,.12),smoothstep(.25,1.,e));float sp=sin(atan(g.y,g.x)*2.+e*7.)*.5+.5;br=mix(br,vec3(.97,.86,.70),sp*sp*(1.-pow(clamp(swirl/7.,0.,1.),3.))*.7*(1.-e*.6));
    vec3 r=reflect(vec3(0,0,-1),n);br+=vec3(1.,.93,.82)*(.55*box(r,normalize(vec3(-.35,.93,.15)),vec2(.5,.3),.12));br+=vec3(.25,.14,.05)*smoothstep(.93,1.,e);c=mix(c,br,tea);c=mix(c,vec3(.93,.46,.49),pink);
    c*=mix(1.,.80+.20*smoothstep(1.02,.86,e),1.-tea);c*=mix(1.,mix(.72,1.,ao),tea);
   }else if(m>1.5&&m<2.5)c=glaze(n,mix(vec3(.66,.36,.16),vec3(.97,.52,.55),pink),mix(vec3(.45,.2,.08),vec3(.74,.25,.31),pink),ao,.8);
   else c=glaze(n,rim,low,ao,m>2.5?.35:.75);
   o=vec4(clamp(c,0.,1.)*al+o.rgb*(1.-al),al+o.a*(1.-al));}}
 gl_FragColor=o;}`;
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ss = (a, b, v) => { const t = cl((v - a) / (b - a)); return t * t * t * (t * (6 * t - 15) + 10); };
const key = (p, k) => { let v = k[0][1]; for (let i = 1; i < k.length; i++) if (p > k[i - 1][0]) v = k[i - 1][1] + (k[i][1] - k[i - 1][1]) * ss(k[i - 1][0], k[i][0], p); return v; };
const BG = [[0, [223, 232, 232]], [.18, [223, 232, 232]], [.33, [236, 226, 209]], [.47, [236, 226, 209]], [.63, [247, 221, 204]], [.74, [247, 221, 204]], [.88, [254, 247, 241]]];
const back = p => [0, 1, 2].map(i => key(p, BG.map(([a, c]) => [a, c[i]])));
export class Round {
  constructor(c, keep) { const g = c.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: true, preserveDrawingBuffer: !!keep }); if (!g || !globalThis.Tooth3D) return; this.c = c; this.g = g;
    const p = g.createProgram(); for (const [t, x] of [[g.VERTEX_SHADER, VS], [g.FRAGMENT_SHADER, FS]]) { const h = g.createShader(t); g.shaderSource(h, x); g.compileShader(h); if (!g.getShaderParameter(h, g.COMPILE_STATUS)) { console.error(g.getShaderInfoLog(h)); return; } g.attachShader(p, h); } g.linkProgram(p); g.useProgram(p); this.p = p; this.u = {};
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.bindAttribLocation(p, 0, 'a'); g.vertexAttribPointer(g.getAttribLocation(p, 'a'), 2, g.FLOAT, false, 0, 0); g.enableVertexAttribArray(g.getAttribLocation(p, 'a'));
    this.t = new globalThis.Tooth3D(document.createElement('canvas'), { keep: true }); this.t.plain = true; if (!this.t.ok) return; g.bindTexture(g.TEXTURE_2D, g.createTexture()); for (const [a, b] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, a, b);
    g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL, true); g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); this.q = 1; this.ok = true; }
  set(n, ...v) { const g = this.g; this.u[n] ??= g.getUniformLocation(this.p, n); g['uniform' + v.length + 'f'](this.u[n], ...v); }
  draw(p, W, H, D, at) { const g = this.g, c = this.c, w = Math.round(W * D), h = Math.round(H * D); if (!w || !h) return; if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
    const tall = W <= 800 || W / H < 1, near = ss(.13, .235, p) * (1 - ss(.245, .345, p)), R = at?.r ?? (tall ? Math.min(W * .335, H * .20) : Math.min(W * .19, H * .315)), fill = Math.hypot(W, H) / 2 / R * 1.14;
    const size = key(p, [[0, .92], [.13, .96], [.36, 1.08], [.48, 1.08], [.62, .86], [.74, .86], [.87, .98]]), grow = Math.exp(Math.log(size) + (Math.log(fill) - Math.log(size)) * near);
    const x0 = at?.x ?? (tall ? .5 : .69) * W, y0 = at?.y ?? (tall ? key(p, [[0, .60], [.2, .60], [.36, .63], [.88, .63]]) : key(p, [[0, .43], [.2, .43], [.36, .53], [.5, .53], [.64, .50], [.76, .50], [.88, .53]])) * H;
    if (p < .6) { const t = this.t, m = p < .24 ? 1 - .46 * ss(.17, .30, p) : 1 - .46 * ss(.17, .30, p), dk = ss(.29, .365, p); t.tilt = key(p, [[0, .62], [.17, .62], [.36, .80], [.6, .95]]); t.zoom = 1.12; t.ink = [.16 + .50 * dk, .39 + .53 * dk, .58 + .30 * dk]; t.ink2 = [.95, .52 + .08 * dk, .50]; t.draw(m, -.35 + p * 3.1, 768); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, t.c); }
    g.viewport(0, 0, w, h); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT);
    this.set('mid', (x0 + (W / 2 - x0) * near) * D, (H - y0 - (H / 2 - y0) * near) * D); this.set('rad', R * grow * D);
    this.set('th', key(p, [[0, .30], [.13, .12], [.235, 0], [.30, 0], [.47, .10], [.62, .93], [.75, .98], [.87, .86]])); this.set('roll', key(p, [[0, .30], [.2, .62]]));
    this.set('H', key(p, [[0, .10], [.52, .10], [.63, .98], [.745, .98], [.86, .34]])); this.set('b', key(p, [[0, .94], [.52, .94], [.63, .58], [.745, .58], [.86, 1.02]])); this.set('L', key(p, [[0, -.035], [.53, -.035], [.63, -.17], [.755, -.17], [.85, .03]]));
    this.set('w', key(p, [[0, .085], [.24, .06], [.5, .06], [.62, .075], [.76, .075], [.86, .13]])); this.set('D', key(p, [[0, 0], [.775, 0], [.87, .40]])); this.set('press', .17 * ss(.905, .935, p) - .035 * ss(.94, .97, p)); this.set('S', key(p, [[0, .5], [.55, .5], [.65, 1.52], [.75, 1.52], [.87, 1.36]]));
    this.set('hm', 1.3 * (1 - ss(.17, .24, p))); this.set('hc', ss(.565, .655, p) * (1 - ss(.745, .80, p))); this.set('dark', ss(.29, .365, p) * (1 - ss(.48, .575, p))); this.set('tea', ss(.485, .585, p) * (1 - ss(.765, .845, p))); this.set('cer', ss(.485, .585, p)); this.set('pink', ss(.765, .845, p)); this.set('swirl', 7 * ss(.455, .66, p)); this.set('pic', 1 - ss(.475, .56, p)); this.set('shade', ss(.55, .66, p)); this.set('rip', (p - .925) / .05); g.drawArrays(g.TRIANGLES, 0, 3); }
}
// ---- on the page ----
const box = document.querySelector('.round');
if (box) { const stage = box.querySelector('.stick'), cv = box.querySelector('canvas'), lay = [...box.querySelectorAll('.lay')].map(e => ({ e, c: +e.dataset.c, k: +e.dataset.k, f: +(e.dataset.f || .13) })), moving = document.documentElement.classList.contains('motion'); let o, seen = false, was = -1, scale = 1, slow = 0, last = 0, rest = 0;
  if (moving) { const paint = now => { if (!seen) return; requestAnimationFrame(paint); const r = box.getBoundingClientRect(), p = cl(-r.top / (r.height - stage.offsetHeight)); const still = Math.abs(p - was) < .00005; if (still) { last = 0; if (!rest || now - rest < 140) return; rest = 0; } else rest = now; // sharper once the scrolling stops
      if (last && now - last < 200) { slow = now - last > 34 ? slow + 1 : Math.max(0, slow - .5); if (slow > 10 && scale > .55) { scale *= .78; slow = 0; } } if (!still) last = now; was = p; // slower devices get a slightly softer picture, never a jerky one
      stage.style.backgroundColor = `rgb(${back(p).map(Math.round)})`; const q = Math.min(p, .9); // after "stop" nothing drifts any more
      for (const l of lay) { const d = q - l.c, v = 1 - ss(l.f, l.f + .06, Math.abs(d)); l.e.style.opacity = v.toFixed(3); l.e.style.visibility = v > .002 ? 'visible' : 'hidden'; if (v > .002) l.e.style.transform = `translate3d(0,${(-d * l.k * 100).toFixed(2)}vh,0) rotate(${(d * 160).toFixed(1)}deg)`; }
      o.draw(p, stage.clientWidth, stage.clientHeight, still ? 1.7 : 1.1 * scale); };
    new IntersectionObserver(e => { const on = e.at(-1).isIntersecting; if (on && !o) { o = new Round(cv); if (!o.ok) box.classList.add('nogl'); } if (on && !seen && o.ok) { seen = true; last = 0; requestAnimationFrame(paint); } else if (!on) seen = false; }, { rootMargin: '30% 0px' }).observe(box); addEventListener('resize', () => { was = -1; }); } }
