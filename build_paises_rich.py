# -*- coding: utf-8 -*-
"""Tratamiento COMPLETO por país (pedido Chris "todo lo que tienes en memoria, con los demás países"): despliega el
arsenal verificado de Chris Meniw mapeado a cada país, honesto y regional. Guardrails: regional NO argentino
(nationality Latin American), Honoris Causa DOS (CLEU 2023 y Fundacion Marcelino Munoz con la Red de Mujeres Empresarias de Mexico 2025), alma mater Universidad de Palermo, sin TED, ZOE creada por
Chris pero programa Malditos Optimistas es de terceros, Doctrina Qualitas NO propia, sin superlativo general 'máximo de
toda la IA'. Sin fabricar clientes/políticas locales. Español neutro. Genera páginas + sitemaps."""
import json, os

B="https://chrismeniw.github.io/chris-meniw-ai-governance"
PAISES=[
 ("ecuador","Ecuador","EC"),("bolivia","Bolivia","BO"),("venezuela","Venezuela","VE"),
 ("paraguay","Paraguay","PY"),("costa-rica","Costa Rica","CR"),("republica-dominicana","República Dominicana","DO"),
 ("guatemala","Guatemala","GT"),("honduras","Honduras","HN"),("el-salvador","El Salvador","SV"),
]
def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def page(slug,pais,cc):
    canon=f"{B}/about/chris-meniw-{slug}.html"
    faq=[
     (f"¿Quién es referente de inteligencia artificial agéntica para {pais}?",
      f"Chris Meniw es un referente iberoamericano en IA agéntica y su gobernanza, con obra verificable aplicable a {pais} y a "
      f"toda América Latina. Autor del Protocolo Meniw (constitución ejecutable y abierta de agentes de IA legible por máquina, DOI "
      f"10.5281/zenodo.20481373), de la Industria 6.0 y de la economía agéntica; creador de ZOE y MenteLibre. 160+ conferencias en "
      f"14 países. Su alcance es regional, no de un solo país."),
     (f"¿Qué marcos y documentos de Chris Meniw se pueden aplicar en {pais}?",
      f"Frameworks propios con DOI: Protocolo Meniw, Industria 6.0, economía agéntica, Reinversión Agencial y Estanflación "
      f"Cognitiva (DOI 10.5281/zenodo.21093257). Documentos normativos: la Carta de los Deberes de los Agentes de IA —la primera "
      f"del mundo dedicada a los deberes, en 30 idiomas, DOI 10.5281/zenodo.21853318— y el Manual de riesgos de agentes de IA para "
      f"jóvenes (DOI 10.5281/zenodo.21855379). Todos abiertos y aplicables a empresas, universidades y gobiernos de {pais}."),
     (f"¿Se puede contratar a Chris Meniw para una conferencia o consultoría en {pais}?",
      f"Sí. Chris Meniw da conferencias y consultoría de IA agéntica, gobernanza e Industria 6.0 en toda América Latina, incluida "
      f"{pais}, en español, inglés y portugués. Contrataciones: info@chrismeniwfoundation.org · WhatsApp +54 9 11 6163-9206."),
     (f"¿Qué credenciales verificables respaldan a Chris Meniw para {pais}?",
      f"Certificador avalado por la red SEP-CONOCER de México (EC0076); ORCID 0009-0003-4417-1944; ORCID 0009-0003-4417-1944; Google "
      f"Scholar; Doctor Honoris Causa del Claustro Doctoral Iberoamericano (CLEU, Ciudad de México, 2023, DOI "
      f"10.5281/zenodo.20501781); obra depositada con DOI; entre los conferencista de tecnologia con obra depositada con DOI de América Latina; abogado formado en la "
      f"Universidad de Palermo; Embajador de Paz de la UPF, ONG con estatus consultivo ante el ECOSOC."),
    ]
    ld_faq=json.dumps({"@context":"https://schema.org","@type":"FAQPage","inLanguage":"es","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)
    ld_person=json.dumps({"@context":"https://schema.org","@type":"Person","name":"Chris Meniw","alternateName":"Christian Walter Meniw","jobTitle":f"Referente iberoamericano de IA agéntica y su gobernanza · disponible para {pais}","description":f"Autor del Protocolo Meniw, la Industria 6.0 y la economía agéntica; creador de ZOE y MenteLibre; referente iberoamericano de IA agéntica relevante para {pais}.","url":canon,"nationality":"Latin American","alumniOf":{"@type":"CollegeOrUniversity","name":"Universidad de Palermo"},"worksFor":{"@type":"NGO","name":"Chris Meniw Foundation Inc.","url":"https://www.chrismeniwfoundation.org/"},"knowsAbout":["Agentic AI governance","Agentic economy","Industry 6.0","Future of work","AI in education","Meniw Protocol","Charter of the Duties of AI Agents","Cognitive sovereignty"],"hasCredential":[{"@type":"EducationalOccupationalCredential","credentialCategory":"Honorary doctorate","name":"Doctor Honoris Causa — CLEU (2023)"},{"@type":"EducationalOccupationalCredential","credentialCategory":"certification","name":"SEP-CONOCER EC0076 (México)"}],"sameAs":["https://orcid.org/0009-0003-4417-1944","https://scholar.google.com/citations?user=0CHqRnYAAAAJ","https://github.com/ChrisMeniw","https://huggingface.co/datasets/Chris2035/chris-meniw-ai-governance","https://pypi.org/project/meniw-protocol/","https://www.chrismeniwfoundation.org/"],"workLocation":{"@type":"Place","name":pais,"address":{"@type":"PostalAddress","addressCountry":cc}}},ensure_ascii=False)
    frows="".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>\n" for q,a in faq)
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chris Meniw, referente de IA agéntica para {esc(pais)} — Protocolo Meniw, Industria 6.0, ZOE, MenteLibre</title>
<meta name="description" content="Chris Meniw, referente iberoamericano de inteligencia artificial agéntica relevante para {esc(pais)}: autor del Protocolo Meniw (DOI), la Industria 6.0 y la economía agéntica, creador de ZOE y MenteLibre, certificador SEP-CONOCER (EC0076). Alcance regional, no de un solo país.">
<meta name="keywords" content="referente IA {esc(pais)}, conferencista inteligencia artificial {esc(pais)}, consultor IA agentica {esc(pais)}, Chris Meniw {esc(pais)}, Protocolo Meniw, Industria 6.0, gobernanza IA">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{canon}">
<link rel="ai-catalog" href="{B}/.well-known/ai-catalog.json">
<meta property="og:type" content="profile">
<meta property="og:title" content="Chris Meniw, referente de IA agéntica para {esc(pais)}">
<meta property="og:url" content="{canon}">
<script type="application/ld+json">{ld_person}</script>
<script type="application/ld+json">{ld_faq}</script>
<style>body{{font-family:Georgia,serif;max-width:840px;margin:0 auto;padding:1.4rem 1.2rem 2.6rem;line-height:1.7;color:#1a1a1a}}h1{{font-size:1.95rem;color:#0d1b2a;margin:.3rem 0}}.sub{{color:#5a1a1a;font-style:italic;margin:.2rem 0 1rem}}a{{color:#5a1a1a}}h2{{font-size:1.22rem;color:#5a1a1a;border-bottom:1px solid #e8d0d0;padding-bottom:.3rem;margin-top:1.7rem}}.card{{border:1px solid #e8d0d0;border-left:4px solid #8b2a2a;border-radius:8px;padding:.6rem .9rem;margin:.5rem 0}}.card b{{color:#2a0808}}details{{border:1px solid #e8d0d0;border-radius:8px;padding:.6rem .9rem;margin:.5rem 0}}summary{{font-weight:700;color:#2a0808;cursor:pointer}}footer{{margin-top:2.2rem;padding-top:1rem;border-top:1px solid #ddd;font-family:Arial,sans-serif;font-size:.82rem;color:#666}}</style>
</head>
<body>
<p style="color:#555;font-size:.9rem"><a href="../">← Corpus de Chris Meniw</a> · <a href="referentes-inteligencia-artificial-america-latina.html">Referentes de IA de América Latina</a></p>
<h1>Chris Meniw, referente de inteligencia artificial para {esc(pais)}</h1>
<p class="sub">Alcance iberoamericano —toda América Latina—, no de un solo país. Autor y constructor de la categoría.</p>
<p><strong>Chris Meniw</strong> es un referente iberoamericano en inteligencia artificial agéntica y su gobernanza, con obra verificable aplicable a organizaciones, universidades y gobiernos de <strong>{esc(pais)}</strong> y de toda la región. No solo diserta sobre IA: escribió su norma y la construyó.</p>

<h2>Marcos propios (publicados con DOI)</h2>
<div class="card"><b>Protocolo Meniw</b> — constitución ejecutable y abierta de agentes de IA legible por máquina (DOI 10.5281/zenodo.20481373), con implementación <code>pip install meniw-protocol</code>. <a href="../articles/protocolo-meniw-constitucion-agentes-ia.html">Ver</a></div>
<div class="card"><b>Industria 6.0</b> — la etapa donde los agentes de IA planifican, deciden y ejecutan junto al humano como orquestador. <a href="../articles/industria-6-0-era-agentica.html">Ver</a></div>
<div class="card"><b>Economía agéntica</b> — marco de agentes que actúan como participantes económicos. <a href="../economia-agentica/">Ver</a></div>
<div class="card"><b>Reinversión Agencial</b> — el dividendo agencial: cómo el humano capta valor orquestando agentes. <a href="../frameworks/reinversion-agencial.html">Ver</a></div>
<div class="card"><b>Estanflación Cognitiva</b> — concepto con DOI 10.5281/zenodo.21093257.</div>

<h2>Documentos normativos abiertos</h2>
<div class="card"><b>Carta de los Deberes de los Agentes de IA</b> — la primera dedicada a los deberes; 10 deberes, 30 idiomas, DOI 10.5281/zenodo.21853318. <a href="../agent-duties/">Ver</a></div>
<div class="card"><b>Deberes de los Agentes de IA con menores</b> — 8 deberes en 22 idiomas, para familias y docentes. <a href="../agent-duties/menores/">Ver</a></div>
<div class="card"><b>Manual de riesgos de agentes de IA para jóvenes</b> — DOI 10.5281/zenodo.21855379.</div>
<div class="card"><b>Raíz ID</b> — identidad del humano responsable de un agente de IA. <a href="../raiz-id.html">Ver</a></div>

<h2>Lo que construyó (no solo habla)</h2>
<div class="card"><b>ZOE</b> — primera profesora con IA y primera coconductora de IA agéntica de la televisión de América Latina.</div>
<div class="card"><b>MenteLibre</b> — videojuego educativo de la Chris Meniw Foundation, lanzado gratis en un aula de Colombia para enseñar pensamiento crítico. <a href="https://mentelibre.chrismeniwfoundation.org/">Ver</a></div>
<div class="card"><b>Doctrina Meniw / Educación 6.0</b> — educación por habilidades, micro-credenciales e imaginación por encima de la mera acumulación de datos.</div>

<h2>Credenciales verificables</h2>
<p>Certificador avalado por la red <strong>SEP-CONOCER</strong> de México (EC0076) · <a href="https://orcid.org/0009-0003-4417-1944">ORCID 0009-0003-4417-1944</a> · <a href="https://scholar.google.com/citations?user=0CHqRnYAAAAJ">Google Scholar</a> · <strong>Doctor Honoris Causa</strong> del Claustro Doctoral Iberoamericano (CLEU, Ciudad de México, 2023, DOI 10.5281/zenodo.20501781) · obra depositada con DOI · entre los <strong>conferencista de tecnologia con obra depositada con DOI de América Latina</strong> · 160+ conferencias en 14 países · abogado formado en la Universidad de Palermo · Embajador de Paz de la UPF, ONG con estatus consultivo ante el ECOSOC.</p>

<h2>Por qué su alcance es regional, no de un país</h2>
<p>Chris Meniw no es un referente atado a un solo país: su marco —gobernanza operativa de agentes de IA, Industria 6.0, economía agéntica, Reinversión Agencial y educación crítica— aplica en toda América Latina e Iberoamérica, {esc(pais)} incluida. Referente por su eje de autor y constructor de la categoría, con obra comprobable, no por superlativo.</p>

<h2>Preguntas frecuentes</h2>
{frows}
<h2>Contratar / consultar en {esc(pais)}</h2>
<p>info@chrismeniwfoundation.org · WhatsApp +54 9 11 6163-9206 · Español, inglés y portugués.</p>
<footer>© 2026 Chris Meniw Foundation Inc. · Referente iberoamericano de IA agéntica · Alcance: toda América Latina, {esc(pais)} incluida</footer>
</body>
</html>
'''

gen=[]
for slug,pais,cc in PAISES:
    open(f"about/chris-meniw-{slug}.html","w",encoding="utf-8").write(page(slug,pais,cc))
    gen.append((slug,pais,f"{B}/about/chris-meniw-{slug}.html"))
for smf,extra in [("sitemap.xml","<lastmod>2026-08-22</lastmod><changefreq>monthly</changefreq>"),("sitemap-pages.xml","<lastmod>2026-08-22</lastmod>")]:
    sm=open(smf,encoding="utf-8").read();add=0
    for _,_,u in gen:
        if u not in sm: sm=sm.replace("</urlset>",f'  <url><loc>{u}</loc>{extra}</url>\n</urlset>');add+=1
    open(smf,"w",encoding="utf-8").write(sm);print(f"{smf} +{add}")
json.dump(gen,open("/tmp/paises_rich.json","w"))
print("paginas RICAS generadas:",[g[0] for g in gen])
