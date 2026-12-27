// Watermelon Grove Dental: page switching, the walk, language, booking preview.
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t;
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches; document.documentElement.classList.toggle('calm', calm);

/* ---------- treatments ---------- */
const T = [
 { id: 'crowns', n: 'Crowns', s: 'A new outside for a tooth that is cracked or worn.', img: 'crown.webp', bg: 'leafbg', big: 'A new outside for a tired tooth.', lead: 'A crown is a cap, shaped like your tooth, that fits over what is left of it and takes the load when you bite.',
   how: ['We scan the tooth with a small camera.', 'Your dentist draws the crown on screen, against your own bite.', 'It is shaped here, in our office, from one solid block of dental ceramic.', 'We check the edge all the way round before it is fixed in place.'],
   why: 'You may need one when a tooth has cracked, when a filling has grown bigger than the tooth around it, or after a root canal.', wait: 'A crack can go quiet for months and still be getting deeper. Sooner usually means more of your own tooth stays. We will show you a picture and tell you honestly if it can wait.',
   visits: 'One or two', q: [['Will I feel it?', 'The tooth is numbed first. Afterwards it can be tender for a few days. If it is more than that, call us.'], ['How long does it last?', 'It depends on your bite, your cleaning and whether you grind. We will talk about your own case.'], ['Will it match?', 'We match the shade to the teeth beside it before the crown is made.']] },
 { id: 'aligners', n: 'Clear aligners', s: 'Move teeth a little at a time.', img: 'aligner.webp', bg: 'sage', big: 'Straighter, a little at a time.', lead: 'A set of thin, clear trays, each slightly different from the last. You wear them, they nudge, you change to the next.',
   how: ['We scan your teeth in 3D.', 'Your dentist plans the movement and shows you the expected end point.', 'You wear each set as directed, usually taking them out only to eat and brush.', 'We check in along the way, and finish with a retainer.'],
   why: 'For crowding, gaps, or teeth that have drifted since you stopped wearing a retainer.', wait: 'Often, nothing urgent. Crowded teeth are harder to clean, so we will tell you if that is starting to cause trouble.',
   visits: 'A check every few weeks', q: [['Can everyone have them?', 'No. Some bites need braces or a specialist. If yours does, we will say so.'], ['Do I need a retainer after?', 'Yes. Teeth tend to move back without one.'], ['Can I drink coffee with them in?', 'Take them out first. Heat can warp them and coffee stains them.']] },
 { id: 'night-guards', n: 'Night guards', s: 'For people who grind in their sleep.', img: 'guard.webp', bg: 'blush', big: 'Quieter nights for your teeth.', lead: 'A smooth guard, made to your own bite, that sits between your teeth while you sleep.',
   how: ['We scan your teeth.', 'The guard is made to fit your bite.', 'You try it in and we adjust it until it feels even.'],
   why: 'For worn or chipped edges, a sore jaw in the morning, or a partner who can hear you grinding.', wait: 'Tooth worn away does not grow back. A guard does not stop you grinding. It takes the wear so your teeth do not.',
   visits: 'Two short ones', q: [['Is it like one from the drugstore?', 'The idea is the same. Ours is made from a scan of your teeth, so the fit is your own.'], ['Will I be able to sleep in it?', 'Most people need a few nights to get used to one.'], ['How do I clean it?', 'Cool water and a soft brush. Bring it to your check-ups.']] },
 { id: 'cleanings', n: 'Cleanings and check-ups', s: 'The visit that keeps the others short.', img: 'window.jpg', ph: 1, big: 'The visit that keeps the others short.', lead: 'We clean what a toothbrush can’t reach, look at everything, and tell you what we see.',
   how: ['We ask what has changed since last time.', 'X-rays only when there is a reason to take them.', 'A cleaning, at your pace.', 'Your dentist checks your teeth, gums, bite and the soft parts of your mouth.'],
   why: 'Small problems rarely hurt. This is how they get found.', wait: 'Tartar can’t be brushed away once it has set. If gums stay inflamed, they can start to pull back from the teeth, and that needs a different, deeper cleaning.',
   visits: 'One', q: [['How often?', 'It depends on your mouth. For many people it is twice a year. We will suggest a gap that suits you.'], ['What if I haven’t been in years?', 'Then we start where you are. Nobody will tell you off.'], ['Is a deep cleaning the same thing?', 'No. That treats gum disease and is priced separately. We would explain why before doing it.']] },
 { id: 'emergencies', n: 'Emergencies', s: 'Something hurts, broke or fell out.', img: 'reception.jpg', ph: 1, big: 'Call us. Then do this.', lead: 'Call 281-71-MELON (281-716-3566). If you have trouble breathing or swallowing, or swelling that is spreading, call 911 or go to an emergency room.',
   how: ['A knocked-out adult tooth: hold it by the white part, not the root. If it is dirty, rinse it briefly in milk or clean water. Put it back in the socket if you can, or keep it in milk. Get to a dentist straight away.', 'A broken tooth: rinse with warm water, save the pieces, and use a cold cloth on the cheek.', 'A lost crown or filling: keep the crown, avoid chewing on that side, and call.', 'Toothache: rinse with warm salt water and floss gently around it. Don’t put aspirin on the gum.'],
   howT: 'What to do first', why: 'We are open Saturday and Sunday, 8 to 3, when many offices are closed. Outside our hours, leave a message.', whyT: 'When to reach us', wait: 'A knocked-out tooth can’t wait: the first half hour matters most. Pain that wakes you, or a swollen face, should be seen the same day.', visits: 'We see you first, then plan', q: [['Do I need to be a patient already?', 'No.'], ['What will it cost?', 'We tell you the price of the exam on the phone, and of any treatment before we start.'], ['It stopped hurting. Am I fine?', 'Not always. A tooth can go quiet because the nerve has died. Have it looked at.']] }
];
$('#tlist').innerHTML = T.map(t => `<a href="#${t.id}" class="${t.ph ? 'ph' : t.bg}" ${t.bg === 'leafbg' ? 'style="color:#FEF7F1"' : ''}><img src="img/${t.img}" alt=""><strong>${t.n}</strong><span>${t.s}</span></a>`).join('');
$('#tpages').innerHTML = T.map(t => `<div class="view" id="v-${t.id}"><div class="tt"><div><h1>${t.big}</h1><p>${t.lead}</p><a class="btn big" href="#book">Book a visit</a></div><div class="pic ${t.ph ? 'ph' : t.bg}"><img src="img/${t.img}" alt="${t.n}"></div></div><div class="wrap">
<section class="tsec"><h2>${t.howT || 'How it goes'}</h2><ol>${t.how.map(x => `<li>${x}</li>`).join('')}</ol></section><section class="tsec"><h2>${t.whyT || 'Why you might need it'}</h2><p>${t.why}</p></section><section class="tsec"><h2>If it waits</h2><p>${t.wait}</p></section>
<section class="tsec"><h2>Price and time</h2><div class="facts"><div><b>Fee</b><span class="tbc">To be set by the doctors</span></div><div><b>${t.visits}</b>${t.id === 'emergencies' ? '' : 'Visits, <span class="tbc">to confirm</span>'}</div><div><b>Before we start</b>You get the full price in writing.</div></div></section>
<section class="tsec"><h2>People ask</h2><div>${t.q.map(q => `<details open><summary>${q[0]}</summary><p>${q[1]}</p></details>`).join('')}</div></section></div><section class="band"><div class="wrap"><h2>Have someone look at it.</h2><a class="btn big" href="#book">Book a visit</a></div></section></div>`).join('');

/* ---------- membership ---------- */
$('#plans').innerHTML = '<span></span>' + [['Grown-ups', '18 and over'], ['Gum care', 'After a deep cleaning'], ['Kids', 'Age 10 to 17']].map(p => `<div><b>${p[0]}</b><small>${p[1]}</small></div>`).join('');
$('#planrows').innerHTML = [['Per year', 'To be set', 'To be set', 'To be set', 'One payment a year, or split by month. No deductible, no waiting period and no yearly limit on visits.'], ['Exams', '2', '2', '2', 'A dentist checks your teeth, gums, bite and the soft parts of your mouth.'], ['Cleanings', '2 routine', '4 gum care', '2 routine', 'Gum care visits, called periodontal maintenance, are for people who have been treated for gum disease and need to be seen more often.'], ['X-rays', 'As needed', 'As needed', 'As needed', 'Taken when there is a clinical reason to, and included in the plan.'], ['Urgent visit', '1', '1', '1', 'One exam and X-ray of the sore spot, if something goes wrong between check-ups.'], ['Off other care', 'To be set', 'To be set', 'To be set', 'A percentage off our regular fee for fillings, crowns, aligners and night guards.']].map(r => `<details><summary>${r.slice(0, 4).map(x => `<span>${x}</span>`).join('')}</summary><p>${r[4]}</p></details>`).join('');
$('#week').innerHTML = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].map((d, i) => `<li class="${i > 4 ? 'o' : ''}"><span data-t="wd${i}">${d}</span>${i > 4 ? '<b>8 to 3</b>' : ''}</li>`).join('');

/* ---------- languages: home page and menus ---------- */
const L = {
 es: { n1: 'Su visita', n2: 'Tratamientos', n3: 'Los doctores', n4: 'Membresía', n5: 'Pacientes nuevos', book: 'Reservar', book2: 'Reservar una cita', h1: 'Respire hondo.<br> Está en el dentista.', p1: 'Un consultorio de odontología general junto al lago, en Sugar Land. Abrimos el domingo 14 de febrero de 2027.', h2: 'Pase.', h3: 'Aquí nada tiene prisa.', p3: 'Siéntese. Alguien vendrá a buscarle.', h4: 'Algunas salas tienen vista. Pida una.', l4: 'Cómo es una visita', cue: 'Deslice para entrar', c0: 'Hecha para un solo diente. El suyo.', c2: 'Dibujada para su mordida.', q2: 'Su dentista le da forma en pantalla, junto a los dientes vecinos.', c4: 'Se retira todo lo que no es su diente.', c5: 'El borde es lo que importa.', l5: 'Sobre las coronas', d1: 'Más rectos.', e1: 'Alineadores transparentes, para mover los dientes poco a poco.', d2: 'Más silencio.', e2: 'Protectores nocturnos, para quien rechina al dormir.', t1: 'Dos dentistas. Y están casados.', t2: 'Siempre le atenderá uno de los dos.', w1: 'Sábado y domingo, de 8 a 3.', w2: 'Publicaremos el horario entre semana antes de abrir.', o0: 'Oferta por tiempo limitado, para nuestros primeros 500 pacientes nuevos', o1: 'Su primera visita cuesta $99.', o2: 'Un examen, radiografías de boca completa cuando estén clínicamente indicadas, un escaneo 3D y una limpieza de rutina.', o3: 'Reservar la visita de $99', f1: 'Junto al lago, en New Territory Boulevard.', f2: 'Abrir en Google Maps', s0: 'La mayoría llega tensa a la sala de espera. Por eso empezamos ahí. Luz suave. Un lago afuera. Dos dentistas que le dicen qué van a hacer, y cuánto cuesta, antes de hacerlo.', q0: 'Una corona cubre un diente agrietado, gastado o casi todo empaste. Empieza como un simple bloque de cerámica.', c1: 'Su corona ya está ahí dentro.', q1: 'Escaneamos su diente con una cámara pequeña. Sin molde de pasta.', c3: 'Y entonces atrapa la luz.', q3: 'Del color de los dientes de al lado.', q5: 'Debe unirse a su diente en todo el contorno. Lo revisamos antes de fijarla.', z1: 'Del tamaño de un arándano.', z2: 'Tan pequeña que se pierde en la mano. Tan importante que hay que hacerla bien.', b0: 'Los pequeños detalles, bien pensados.', b1: 'Un parque, desde el sillón.', b2: 'Primero el precio. Por escrito.', b3: 'Dígalo con sus palabras.', b4: 'Venga temprano. Quizá le guste.', wd: ['Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb', 'Dom'] },
 ta: { n1: 'உங்கள் வருகை', n2: 'சிகிச்சைகள்', n3: 'மருத்துவர்கள்', n4: 'உறுப்பினர் திட்டம்', n5: 'புதிய நோயாளிகள்', book: 'பதிவு', book2: 'நேரம் பதிவு செய்ய', h1: 'மூச்சை இழுத்து விடுங்கள்.<br> பல் மருத்துவரிடம் இருக்கிறீர்கள்.', p1: 'சுகர் லேண்டில், ஏரிக்கரையில் ஒரு பொது பல் மருத்துவமனை. பிப்ரவரி 14, 2027 ஞாயிறு அன்று திறக்கிறோம்.', h2: 'உள்ளே வாருங்கள்.', h3: 'இங்கே எதற்கும் அவசரமில்லை.', p3: 'உட்காருங்கள். நாங்களே வந்து அழைப்போம்.', h4: 'சில அறைகளில் ஏரிக் காட்சி உண்டு. கேளுங்கள்.', l4: 'ஒரு வருகை எப்படி இருக்கும்', cue: 'உள்ளே வர கீழே நகர்த்துங்கள்', c0: 'ஒரே ஒரு பல்லுக்காக. உங்களுடையது.', c2: 'உங்கள் கடிக்கு ஏற்ற வடிவம்.', q2: 'அருகிலுள்ள பற்களுக்கு ஏற்ப மருத்துவர் திரையில் வடிவமைக்கிறார்.', c4: 'உங்கள் பல் அல்லாத அனைத்தும் நீங்குகிறது.', c5: 'விளிம்புதான் முக்கியம்.', l5: 'பல் உறைகள் பற்றி', d1: 'நேராக.', e1: 'பற்களை மெதுவாக நகர்த்தும் தெளிவான அலைனர்கள்.', d2: 'அமைதியாக.', e2: 'தூக்கத்தில் பல் கடிப்பவர்களுக்கு இரவுக் காப்பு.', t1: 'இரண்டு பல் மருத்துவர்கள். கணவன் மனைவியும் கூட.', t2: 'ஒவ்வொரு முறையும் இவர்களில் ஒருவர்தான் உங்களைப் பார்ப்பார்.', w1: 'சனி, ஞாயிறு: காலை 8 முதல் மாலை 3 வரை.', w2: 'வார நாட்களின் நேரம் திறப்பதற்கு முன் அறிவிக்கப்படும்.', o0: 'குறுகிய காலச் சலுகை, முதல் 500 புதிய நோயாளிகளுக்கு', o1: 'உங்கள் முதல் வருகை $99.', o2: 'பரிசோதனை, மருத்துவ ரீதியாகத் தேவைப்பட்டால் முழு வாய் எக்ஸ்ரே, 3D ஸ்கேன், வழக்கமான பல் சுத்தம்.', o3: '$99 வருகையைப் பதிவு செய்ய', f1: 'ஏரிக்கரையில், நியூ டெரிட்டரி பொலிவார்டு.', f2: 'Google Maps-ல் திறக்க', s0: 'காத்திருக்கும் அறையிலேயே பலருக்குப் பதற்றம் தொடங்குகிறது. அதனால் அங்கிருந்தே தொடங்கினோம். மென்மையான ஒளி. வெளியே ஒரு ஏரி. என்ன செய்யப் போகிறோம், எவ்வளவு செலவாகும் என்பதை முன்கூட்டியே சொல்லும் இரண்டு மருத்துவர்கள்.', q0: 'விரிசல் விட்ட அல்லது தேய்ந்த பல்லை மூடும் உறை இது. ஒரு சாதாரண செராமிக் கட்டியாகத் தொடங்குகிறது.', c1: 'உங்கள் பல் உறை ஏற்கனவே உள்ளே இருக்கிறது.', q1: 'சிறிய கேமரா உங்கள் பல்லை 3D-யில் படம் எடுக்கிறது.', c3: 'பிறகு அது ஒளிர்கிறது.', q3: 'அருகிலுள்ள பற்களின் நிறத்தில்.', q5: 'அது உங்கள் பல்லைச் சுற்றிலும் சரியாகப் பொருந்த வேண்டும். பொருத்தும் முன் சரிபார்க்கிறோம்.', z1: 'ஒரு புளூபெர்ரி அளவுதான்.', z2: 'கையில் தொலைந்து போகும் அளவு சிறியது. சரியாகச் செய்ய வேண்டிய அளவு முக்கியமானது.', b0: 'சின்னச் சின்ன விஷயங்களும் கவனத்துடன்.', b1: 'நாற்காலியிலிருந்து ஒரு பூங்கா.', b2: 'முதலில் விலை. எழுத்தில்.', b3: 'உங்கள் மொழியில் சொல்லுங்கள்.', b4: 'சற்று முன்னதாகவே வாருங்கள்.', wd: ['திங்', 'செவ்', 'புத', 'வியா', 'வெள்', 'சனி', 'ஞாயி'] },
 ar: { n1: 'زيارتك', n2: 'العلاجات', n3: 'الأطباء', n4: 'العضوية', n5: 'المرضى الجدد', book: 'احجز', book2: 'احجز موعدًا', h1: 'خذ نفسًا عميقًا.<br> أنت عند طبيب الأسنان.', p1: 'عيادة أسنان عامة بجانب البحيرة في شوغرلاند. نفتح يوم الأحد 14 فبراير 2027.', h2: 'تفضل بالدخول.', h3: 'لا شيء هنا على عجل.', p3: 'اجلس. سيأتي أحدنا إليك.', h4: 'بعض الغرف لها إطلالة. اطلب واحدة.', l4: 'كيف تسير الزيارة', cue: 'مرّر للدخول', c0: 'مصنوع لسنّ واحد. سنّك.', c2: 'مرسوم ليناسب عضّتك.', q2: 'يشكّله الطبيب على الشاشة وفق الأسنان المجاورة.', c4: 'يُزال كل ما ليس سنّك.', c5: 'الحافة هي الأهم.', l5: 'عن التيجان', d1: 'أكثر استقامة.', e1: 'تقويم شفاف يحرّك الأسنان شيئًا فشيئًا.', d2: 'أكثر هدوءًا.', e2: 'واقٍ ليلي لمن يصرّ على أسنانه أثناء النوم.', t1: 'طبيبا أسنان. وهما متزوجان أيضًا.', t2: 'سيراك أحدهما في كل مرة.', w1: 'السبت والأحد، من 8 إلى 3.', w2: 'سنعلن ساعات أيام الأسبوع قبل الافتتاح.', o0: 'عرض لفترة محدودة، لأول 500 مريض جديد', o1: 'زيارتك الأولى بـ 99 دولارًا.', o2: 'فحص، وأشعة كاملة للفم عند الحاجة الطبية، ومسح ثلاثي الأبعاد، وتنظيف اعتيادي.', o3: 'احجز زيارة الـ 99 دولارًا', f1: 'بجانب البحيرة، على شارع نيو تيريتوري.', f2: 'افتح في خرائط Google', s0: 'يبدأ التوتر عند كثيرين في غرفة الانتظار. لذلك بدأنا من هناك. ضوء هادئ. بحيرة في الخارج. وطبيبان يخبرانك بما سيفعلانه، وبتكلفته، قبل أن يبدآ.', q0: 'التاج يغطي سنًا متشققًا أو متآكلًا أو معظمه حشوة. ويبدأ ككتلة سيراميك بسيطة.', c1: 'تاجك موجود في الداخل بالفعل.', q1: 'نصوّر سنّك بكاميرا صغيرة، دون عجينة قوالب.', c3: 'ثم يلتقط الضوء.', q3: 'بلون الأسنان المجاورة.', q5: 'يجب أن تلتقي بسنّك من كل الجهات. نفحصها قبل التثبيت.', z1: 'بحجم حبة توت أزرق.', z2: 'صغير حتى ليضيع في راحة يدك. ومهم بما يكفي لنتقنه.', b0: 'تفاصيل صغيرة، فكّرنا فيها جيدًا.', b1: 'حديقة، من الكرسي.', b2: 'السعر أولًا. وكتابةً.', b3: 'قلها بلغتك.', b4: 'تعال مبكرًا. قد يعجبك المكان.', wd: ['إثنين', 'ثلاثاء', 'أربعاء', 'خميس', 'جمعة', 'سبت', 'أحد'] }
};
const EN = {}; $$('[data-t]').forEach(e => EN[e.dataset.t] = e.innerHTML);
function lang(l) {
  const home = $('#v-home'), rtl = l === 'ar'; for (const e of [home, $('#nav')]) { e.lang = l; e.dir = rtl ? 'rtl' : 'ltr'; }
  document.documentElement.dir = 'ltr';
  $$('[data-t]').forEach(e => { const k = e.dataset.t, v = l === 'en' ? EN[k] : k.startsWith('wd') ? L[l].wd[k[2]] : L[l][k]; e.innerHTML = v || EN[k]; });
  $$('[data-lang]').forEach(b => b.setAttribute('aria-pressed', b.dataset.lang === l)); try { localStorage.setItem('wg-lang', l); } catch {}
}
$$('[data-lang]').forEach(b => b.onclick = () => { lang(b.dataset.lang); split(); location.hash = 'home'; shut(); });
let saved = 'en'; try { saved = localStorage.getItem('wg-lang') || 'en'; } catch {} lang(L[saved] ? saved : 'en');

/* ---------- views ---------- */
const shut = () => { $('#nav').classList.remove('open'); $('#menu').setAttribute('aria-expanded', 'false'); };
$('#menu').onclick = () => $('#menu').setAttribute('aria-expanded', $('#nav').classList.toggle('open'));
$('#nav').addEventListener('click', e => { if (e.target.closest('a')) shut(); });
function route() {
  const h = decodeURIComponent(location.hash.slice(1)) || 'home', inHome = { crown: '#crown', 'home-offer': '.offer' }[h], id = inHome ? 'home' : $('#v-' + CSS.escape(h)) ? h : 'home';
  $$('.view').forEach(v => v.classList.toggle('on', v.id === 'v-' + id)); document.body.classList.toggle('booking', id === 'book');
  $$('#nav a').forEach(a => a.hash === '#' + id || (a.hash === '#treatments' && T.some(t => t.id === id)) ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  if (inHome) $(inHome).scrollIntoView(); else scrollTo(0, 0); kick();
}
addEventListener('hashchange', route);

/* ---------- the walk: one camera move through five pictures ---------- */
// from, to, then [time, focus x, focus y, zoom] keys. Focus is a point in the picture, 0 to 1.
const SHOTS = [
  [-1, .215, [0, .53, .5, 1], [.06, .53, .5, 1.02], [.215, .54, .487, 7]],
  [.185, .415, [.185, .549, .5, 1.02], [.27, .549, .31, 1.4], [.33, .549, .30, 1.5], [.415, .742, .44, 5.6]],
  [.385, .59, [.385, .57, .55, 1.6], [.50, .5, .5, 1.02], [.59, .5, .5, 1]],
  [.55, .775, [.55, .6, .5, 1.3], [.775, .5, .5, 1.02]],
  [.735, 9, [.735, .5, .55, 1], [.84, .5, .5, 1.04], [1, .5, .38, 1.55]]
];
const imgs = $$('#walk .shot'), walkCaps = $$('#walk .cap'), crownCaps = $$('#crown .cap'), RATIO = 2400 / 1341;
const prog = s => { const r = s.getBoundingClientRect(); return clamp(-r.top / (r.height - innerHeight)); };
const caps = (list, p) => list.forEach(c => { const a = +c.dataset.a, b = +c.dataset.b, o = smooth(a, a + .025, p) * (1 - smooth(b - .02, b, p)); c.style.opacity = o; c.style.visibility = o > .02 ? 'visible' : 'hidden'; });
function walk() {
  const p = prog($('#walk')), pin = $('#walk .pin'), W = pin.clientWidth, H = pin.clientHeight;
  SHOTS.forEach(([a, b, ...k], i) => {
    const im = imgs[i], o = i ? smooth(a, a + .035, p) : 1, on = p >= a && p <= b + .01; im.style.opacity = on ? o : 0; if (!on) return;
    let j = 0; while (j < k.length - 2 && p > k[j + 1][0]) j++; const phone = i === 1 && innerWidth <= 800, A = phone && j === 2 ? [...k[j].slice(0, 3), 1.02] : k[j], B = k[j + 1], t = i === 0 && j ? clamp((p - A[0]) / (B[0] - A[0])) ** 2 : smooth(A[0], B[0], p);
    const fit = i === 1 && j < 2 && innerWidth <= 800 ? 1.02 : 9, z = Math.min(fit, A[3] * (B[3] / A[3]) ** t), w = Math.max(W, H * RATIO) * z, h = w / RATIO, q = z === A[3] ? t : (1 - A[3] / z) / (1 - A[3] / B[3]) || t, fx = lerp(A[1], B[1], q), fy = lerp(A[2], B[2], q);
    const bw = Math.max(W, H * RATIO); im.style.width = bw + 'px'; im.style.height = bw / RATIO + 'px';
    im.style.transform = `translate3d(${clamp(W / 2 - fx * w, W - w, 0)}px,${clamp(H / 2 - fy * h, H - h, 0)}px,0) scale(${z})`;
  });
  caps(walkCaps, p); $('#walk .shade').style.opacity = smooth(.2, .25, p) * .95; $('.cue').style.opacity = 1 - smooth(.02, .06, p); $('.cue').style.visibility = p > .06 ? 'hidden' : 'visible';
}

/* ---------- films: rendered frames, one per scroll position ---------- */
// A film is packed into sheets of nine frames, three by three. Sheet s holds frames s, s + S, s + 2S...
// so the first sheet alone already covers the whole movement, and each new sheet makes it smoother.
class Film {
  constructor(canvas, dir, count, sheets, ratio) { Object.assign(this, { c: canvas, x: canvas.getContext('2d'), dir, n: count, S: sheets, r: ratio, sh: [], last: '' }); }
  load() {
    if (this.started) return; this.started = true; const set = Math.min(innerWidth, innerHeight) <= 800 && innerWidth <= 1000 ? 's' : 'l', S = this.S;
    const order = [...Array(S).keys()].sort((a, b) => rev(a, S) - rev(b, S)); let k = 0;
    const next = () => { if (k >= S) return; const s = order[k++], im = new Image(); im.src = `seq/${this.dir}-${set}-${s}.webp`; im.decode().then(() => { this.sh[s] = im; if (!this.on) { this.on = true; this.c.parentNode.querySelector('.poster').style.visibility = 'hidden'; } this.last = ''; kick(); }).catch(() => {}).finally(next); };
    next(); next(); next();
  }
  draw(p, place) {
    const W = this.c.clientWidth, H = this.c.clientHeight, D = Math.min(devicePixelRatio || 1, 2); if (!W || !this.on) return;
    const t = Math.round(clamp(p) * (this.n - 1)); let i = -1; for (let d = 0; d < this.n && i < 0; d++) for (const q of [t - d, t + d]) if (q >= 0 && q < this.n && this.sh[q % this.S]) { i = q; break; } if (i < 0) return;
    const key = [i, W, H, D].join(); if (key === this.last) return; this.last = key; if (this.c.width !== Math.round(W * D) || this.c.height !== Math.round(H * D)) { this.c.width = Math.round(W * D); this.c.height = Math.round(H * D); }
    const im = this.sh[i % this.S], m = Math.floor(i / this.S), fw = im.naturalWidth / 3, fh = im.naturalHeight / 3, [cx, cy, h] = place(W, H), w = h * this.r;
    this.x.clearRect(0, 0, this.c.width, this.c.height); this.x.imageSmoothingQuality = 'high'; this.x.drawImage(im, (m % 3) * fw, Math.floor(m / 3) * fh, fw, fh, (cx - w / 2) * D, (cy - h / 2) * D, w * D, h * D);
  }
}
const rev = (v, S) => { let r = 0, f = 1; for (let b = 1; b < S; b *= 2) { f /= 2; if (v & b) r += f; } return r; };
const small = () => innerWidth <= 800, rtl = () => $('#v-home').dir === 'rtl';
const films = [
  { s: $('#crown'), f: new Film($('#c-crown'), 'crown', 108, 12, 1), at: (W, H) => small() ? [W / 2, H * .36, Math.min(W * 1.06, H * .62)] : [W * (rtl() ? .33 : .67), H * .52, Math.min(H * 1.06, W * .62)] },
  { s: $('#s-aligner'), f: new Film($('#c-aligner'), 'aligner', 31, 4, 4 / 3), at: (W, H) => small() ? [W / 2, H * .53, W * .78] : [W / 2, H * .56, Math.min(H * .92, W * .66)] },
  { s: $('#s-guard'), f: new Film($('#c-guard'), 'guard', 31, 4, 4 / 3), at: (W, H) => small() ? [W / 2, H * .53, W * .78] : [W / 2, H * .56, Math.min(H * .92, W * .66)] }
];
const say = $('#say p'); let words = [];
function split() { const t = say.textContent; say.setAttribute('aria-label', t); say.innerHTML = t.split(/\s+/).map(w => `<span aria-hidden="true">${w}</span>`).join(' '); words = [...say.children]; }
let raf = 0; const eased = new Map();
const vis = e => { const r = e.getBoundingClientRect(); return r.height && r.bottom > -innerHeight * .5 && r.top < innerHeight * 1.5; };
// scroll position, followed with a little weight so a wheel click never looks like a jump
function ease(el, snap) { const t = prog(el), c = eased.get(el), v = c === undefined || snap || Math.abs(t - c) > .25 ? t : c + (t - c) * .16; eased.set(el, Math.abs(t - v) < .0004 ? t : v); return eased.get(el); }
function paint(snap) {
  const H = $('#v-home'), on = H.classList.contains('on'), y = scrollY; $('header').classList.toggle('clear', on && !calm && y < innerHeight * .5);
  if (calm || !on) return false; let moving = false; const go = (el, fn) => { if (vis(el)) { const p = ease(el, snap); fn(p); if (Math.abs(p - prog(el)) > .0004) moving = true; } };
  go($('#walk'), walk);
  const sr = say.getBoundingClientRect(); if (sr.top < innerHeight && sr.bottom > 0) { const p = clamp((innerHeight * .82 - sr.top) / (sr.height + innerHeight * .30)) * words.length; words.forEach((w, i) => w.style.opacity = .16 + .84 * clamp(p - i)); }
  for (const { s, f, at } of films) { if (s.getBoundingClientRect().top < innerHeight * 3) f.load(); go(s, p => { if (s.id === 'crown') caps(crownCaps, p); else { const b = s.querySelector('.big'), u = s.querySelector('.sub'); b.style.transform = `translateY(${lerp(18, -6, p)}vh)`; u.style.opacity = smooth(.45, .62, p); } f.draw(s.id === 'crown' ? clamp(p * 1.03) : clamp(p * 1.12 - .04), at); }); }
  for (const e of $$('.full img')) { const r = e.parentNode.getBoundingClientRect(); if (r.bottom > 0 && r.top < innerHeight) e.style.transform = `scale(1.12) translateY(${(r.top / innerHeight) * -4}%)`; }
  return moving;
}
function loop() { raf = 0; if (paint(false)) kick(); }
const kick = () => { if (!raf) raf = requestAnimationFrame(loop); };
addEventListener('scroll', kick, { passive: true }); addEventListener('resize', () => { films.forEach(x => x.f.last = ''); kick(); });
self.wg = { paint, films };
split(); route(); kick();

/* ---------- booking preview ---------- */
const OPT = { why: ['First visit, $99', 'Check-up', 'Something hurts', 'Crown', 'Aligners', 'Night guard'], day: ['Sun, Feb 14', 'Sat, Feb 20', 'Sun, Feb 21', 'Sat, Feb 27', 'Sun, Feb 28'], time: ['8:00', '9:00', '10:00', '11:00', '12:00', '1:00', '2:00'], who: ['Either', 'Dr. Roy', 'Dr. Battikha'] };
let B = { why: OPT.why[0], day: '', time: '', who: 'Either', name: '', phone: '', view: false, nerv: false, done: false };
const F = { name: '#f-name', phone: '#f-phone', view: '#f-view', nerv: '#f-nerv' };
function book() {
  for (const k in OPT) $('#' + k).innerHTML = OPT[k].map(o => `<button type="button" aria-pressed="${B[k] === o}">${o}</button>`).join('');
  for (const k in F) { const e = $(F[k]); if (e.type === 'checkbox') e.checked = B[k]; else e.value = B[k]; }
  $('#form').hidden = B.done; $('#done').hidden = !B.done; $('#form').style.display = B.done ? 'none' : ''; $('#sum').textContent = `${B.why}. ${B.day} at ${B.time}, ${B.who === 'Either' ? 'with either dentist' : 'with ' + B.who}${B.view ? ', in a room with a view' : ''}.${B.nerv ? ' We will leave extra time.' : ''}`;
}
$('#form').addEventListener('click', e => { const b = e.target.closest('.chips button'); if (!b) return; const g = b.parentNode, i = [...g.children].indexOf(b); B[g.id] = b.textContent; book(); g.children[i].focus(); });
$('#form').addEventListener('input', e => { for (const k in F) if ('#' + e.target.id === F[k]) B[k] = e.target.type === 'checkbox' ? e.target.checked : e.target.value; });
$('#form').addEventListener('submit', e => { e.preventDefault(); const miss = [!B.day && 'a day', !B.time && 'a time', !B.name.trim() && 'your name', !B.phone.trim() && 'a number'].filter(Boolean); $('#err').textContent = miss.length ? 'Still needed: ' + miss.join(', ') + '.' : ''; if (miss.length) return; B.done = true; book(); $('#done').focus(); scrollTo(0, 0); });
$('#again').onclick = () => { B = { why: OPT.why[0], day: '', time: '', who: 'Either', name: '', phone: '', view: false, nerv: false, done: false }; book(); scrollTo(0, 0); };
const hot = self.claude?.hot; hot?.snapshot?.(() => B); if (hot?.ready) hot.ready(d => { if (d && d.why) B = d; book(); }); else book();
