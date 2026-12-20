# Atribución del Aporte Cognitivo

## Norma de registro y trazabilidad de las contribuciones humanas identificables al entrenamiento de sistemas de inteligencia artificial

**Autor:** Chris Meniw — investigador en gobernanza de inteligencia artificial
ORCID: 0009-0003-4417-1944
**Entidad:** Chris Meniw Foundation Inc. (EIN 36-5200418)
**Versión:** 1.0 — 19 de diciembre de 2026
**Licencia:** Creative Commons Atribución 4.0 Internacional (CC BY 4.0)

---

## 1. El problema: sin atribución, ningún derecho es exigible

El debate sobre qué se le debe a quien alimenta con su trabajo a un sistema de
inteligencia artificial está saturado de propuestas sobre **cuánto** pagar y
vacío en la única pregunta que las vuelve aplicables: **a quién**.

Las confederaciones sindicales reclaman que las ganancias se compartan. Varios
legisladores proponen tributos, fondos y dividendos. La academia propone marcos de
compensación. Ninguna de esas piezas puede ejecutarse, porque **no existe en
ninguna jurisdicción del mundo la obligación de registrar qué personas
identificables aportaron el contenido, el criterio o los datos que entrenaron un
modelo**. Un derecho cuyo titular no puede ser determinado no es un derecho: es
una aspiración.

Esta norma propone la pieza faltante. No fija tarifas ni porcentajes. Establece el
deber de **saber de quién aprendió el sistema**, y de poder demostrarlo.

La asimetría que corrige se resume así: la regulación vigente obliga a que el
sistema sea transparente **ante** el trabajador, y no obliga a que el trabajador
sea visible **dentro** del sistema.

## 2. Estado del arte verificado

### 2.1. Hasta dónde llega hoy la obligación jurídica

| Instrumento | Unidad de documentación exigida | ¿Llega a la persona? |
|---|---|---|
| Reglamento (UE) 2024/1689, art. 53(1)(d), y plantilla de la Oficina de IA C(2025) 5235 final, de 24-jul-2025 | El **10 % superior de los nombres de dominio** por volumen de contenido extraído, por modalidad; para pymes, el 5 % o 1.000 dominios. Más tipo, volumen y características generales de los datos | **No.** Se detiene en el dominio, nunca en el autor del contenido |
| Anexo XI, sección 1, punto 2(c) del mismo Reglamento | Tipo y procedencia de los datos y metodologías de curación, dirigido a la Oficina de IA y a proveedores posteriores | **No.** Y el destinatario de la información no es quien aportó |
| California, AB 2013, vigente desde el 1-ene-2026 | Resumen de alto nivel por conjunto de datos, con volúmenes en rangos | **No** |
| Colorado, SB 26-189, vigente desde el 1-ene-2027 | Descripción de las **categorías** de datos. Es un retroceso respecto de la norma que sustituyó | **No** |
| ISO/IEC 42001, controles A.7.2 a A.7.6, y NIST AI Risk Management Framework, MAP 4.1 y MEASURE 2.1 | Registros de procedencia auditables, sin definir la unidad | **No.** Y son marcos voluntarios |

### 2.2. Lo que la técnica ya permite, y nadie exige

La incapacidad de atribuir no es técnica. Está resuelta:

- **Croissant 1.1** de MLCommons, combinado con **W3C PROV-O**, permite atribuir
  registro por registro a los agentes responsables de su creación.
- La **Identity Assertion** del CAWG, sobre **C2PA**, añade el «quién» a la cadena
  de procedencia de un contenido.
- **Data Shapley**, las **funciones de influencia** y el marco **Shapley Royalty
  Share** calculan la contribución marginal de un aporte al desempeño de un modelo,
  es decir, ya resuelven el reparto proporcional.

Existe además prueba comercial de viabilidad: hay mercados de contenido para
entrenamiento que pagan por uso medido con telemetría. Medir el uso en inferencia
es practicable hoy.

**La conclusión es incómoda y es el fundamento de esta norma: la atribución no se
hace porque nadie está obligado a hacerla, no porque no pueda hacerse.**

### 2.3. Lo más cercano que existe, y por qué no es esto

El antecedente más próximo es el **TRAIN Act** de los Estados Unidos —S. 2455,
presentado el 24 de julio de 2025, y H.R. 7209, presentada el 22 de enero de
2026—, que crea una citación administrativa para que un titular de derechos de
autor pueda determinar si su obra fue usada para entrenar un modelo, previa
declaración jurada de creencia de buena fe.

Se diferencia de esta norma en tres puntos decisivos:

1. **Su objeto es la obra protegida**, no el aporte cognitivo de una persona en el
   curso de su trabajo.
2. **Carga la averiguación en quien aporta**: hay que sospechar, jurar y litigar
   para saber. Esta norma invierte esa carga: el registro debe existir desde el
   origen y responder por sí mismo.
3. **Es un remedio procesal posterior**, no un deber de registro previo.

## 3. Definiciones

**Aporte cognitivo identificable:** todo contenido, decisión, respuesta,
diagnóstico, corrección, calificación, anotación o dato de desempeño producido por
una persona determinada o determinable, que es incorporado a un conjunto de
entrenamiento, ajuste o evaluación de un sistema de inteligencia artificial, con
independencia de que constituya invención patentable, modelo de utilidad u obra
protegida por el derecho de autor.

**Registro de atribución:** base de datos vinculada a una versión identificada de
un modelo, que asocia cada lote de datos de entrenamiento con las personas
identificables que lo originaron, en los términos del artículo 2.

**Operador:** quien desarrolla, entrena, ajusta o pone en servicio el sistema.
**Aportante:** la persona cuyo aporte cognitivo integra el conjunto.
**Proveedor de datos:** quien entrega al operador datos originados por aportantes,
incluido el empleador que entrega datos de desempeño de sus trabajadores.

## 4. Articulado

**Artículo 1.º — Deber de registro de atribución.**
Todo operador que entrene, ajuste o evalúe un sistema de inteligencia artificial
con aportes cognitivos identificables debe constituir y mantener un registro de
atribución. El deber nace con la incorporación del primer aporte y subsiste
mientras alguna versión del sistema permanezca en servicio.

**Artículo 2.º — Contenido mínimo del registro.**
Por cada lote de datos incorporado, el registro debe consignar: la identidad de
los aportantes o el identificador seudonimizado que permita su determinación por
el responsable; la fecha de incorporación; el origen y el título jurídico por el
cual el operador recibió los datos; el proveedor de datos interviniente; la
finalidad declarada; las versiones del modelo en las que el lote fue utilizado; y,
cuando sea técnicamente practicable, la medida de contribución calculada conforme
al artículo 6.º.

**Artículo 3.º — Sujeto obligado y responsabilidad solidaria.**
El deber recae sobre el **operador del sistema**, y no se traslada por contrato.
El proveedor de datos que entrega aportes cognitivos identificables responde
solidariamente por la integridad de la información de origen que suministró, y
debe entregarla en forma trazable. La transferencia, cesión, licencia o fusión del
sistema o del conjunto de entrenamiento transmite el registro junto con el activo.

**Artículo 4.º — Derecho de consulta del aportante.**
Toda persona tiene derecho a consultar si sus aportes cognitivos integran el
conjunto de entrenamiento de un sistema determinado, en qué versiones fue
utilizado y bajo qué título jurídico fue incorporado. La respuesta debe ser
completa, sin costo para el solicitante, en lenguaje comprensible y emitida en un
plazo cierto. **La averiguación no puede cargarse sobre el aportante:** no se le
puede exigir declaración de sospecha previa, juramento, patrocinio letrado ni
pago. Este derecho subsiste tras extinguida la relación laboral o contractual.

**Artículo 5.º — Conservación, auditoría y prueba.**
El registro debe conservarse mientras el sistema esté en servicio y por el plazo
de prescripción posterior, y estar disponible para la autoridad de aplicación y
para la representación de los trabajadores en lo que corresponda a su colectivo.
**La ausencia o la insuficiencia del registro hace presumir el uso del aporte
invocado por el reclamante**, por asimetría de información y porque el deber de
documentar pesa sobre quien controla el proceso.

**Artículo 6.º — Medida de la contribución.**
Cuando el estado de la técnica lo permita, el operador debe calcular y consignar
la contribución relativa de cada lote al desempeño del sistema, mediante métodos
reproducibles y documentados. Esta medida no determina por sí sola obligación
patrimonial alguna: constituye la base objetiva sobre la cual cualquier
compensación pueda ser pactada, negociada colectivamente o fijada por la norma que
corresponda.

**Artículo 7.º — Prohibición de represalia.**
La negativa de una persona a que sus aportes integren un conjunto de entrenamiento,
cuando tal negativa sea jurídicamente admisible, y el ejercicio del derecho de
consulta del artículo 4.º, no pueden ser causa de despido, de calificación
desfavorable ni de perjuicio de ninguna especie.

**Artículo 8.º — Interoperabilidad y publicidad del registro.**
El registro debe expresarse en un formato legible por máquina e interoperable.
**No es público.** Es accesible al aportante respecto de sus propios aportes, a la
autoridad de aplicación, y a la representación colectiva en forma agregada.

## 5. Perfil técnico mínimo de implementación

Esta norma no inventa un formato. Se implementa sobre lo que ya existe:

1. **Estructura del registro:** Croissant 1.1 de MLCommons para la descripción del
   conjunto, extendido con W3C PROV-O para la cadena `prov:wasAttributedTo` a
   nivel de registro o de lote.
2. **Procedencia del contenido:** C2PA con la Identity Assertion del CAWG cuando el
   aporte tenga forma de archivo o de contenido firmado.
3. **Medida de contribución:** Data Shapley, funciones de influencia o métodos
   equivalentes, con publicación de la metodología y de la semilla.
4. **Seudonimización:** el identificador del aportante en el registro operativo
   debe ser seudonimizado, con la tabla de correspondencia bajo control del
   responsable y accesible solo para responder el artículo 4.º o un requerimiento
   de la autoridad.
5. **Gobernanza:** los controles A.7.2 a A.7.6 de ISO/IEC 42001 y las funciones MAP
   4.1 y MEASURE 2.1 del NIST AI Risk Management Framework ya describen los
   registros de procedencia auditables; esta norma define la unidad que a ellos les
   falta, que es **la persona aportante**.

## 6. Privacidad: por qué el registro no puede ser público

Un registro de personas identificables es, en sí mismo, un tratamiento de datos
personales, y una norma de atribución mal diseñada crearía el problema que
pretende resolver. Por eso el artículo 8.º establece que el registro no es público;
por eso el artículo 2.º admite la seudonimización como forma normal de llevarlo; y
por eso el derecho del artículo 4.º es un derecho de consulta del propio aportante
sobre sus propios aportes, y no un derecho de terceros a inspeccionar quién está
dentro de un conjunto de datos. La atribución que esta norma ordena es **auditable,
no exhibible**.

## 7. Qué no propone esta norma

- No fija tarifas, porcentajes ni obligación de pago: establece quién debe saber
  qué, de modo que cualquier regla de compensación posterior sea ejecutable.
- No otorga al aportante la titularidad del sistema, del modelo ni del conjunto de
  entrenamiento.
- No es un derecho sobre la voz, la imagen o el nombre, que cuentan con tutela
  propia.
- No es una norma de neuroderechos: no tiene por objeto la actividad cerebral.
- No prohíbe entrenar sistemas con datos de desempeño ni condiciona el desarrollo
  de inteligencia artificial: ordena documentarlo.
- No exige publicar la identidad de ninguna persona.

## 8. Objeciones anticipadas

**«La titularidad individual del dato es ineficiente.»** Se ha demostrado
formalmente que asignar a cada trabajador la titularidad de sus datos genera
externalidades negativas entre trabajadores y que el óptimo se alcanza por vía
colectiva. La objeción es válida contra un derecho individual de propiedad, y esta
norma no crea uno: crea un deber de registro cuyo beneficiario puede ser tanto la
persona como su representación colectiva. La atribución es precisamente la
condición de posibilidad de una negociación colectiva informada: sin saber qué
aportó el colectivo, no hay nada que negociar.

**«Las obligaciones no pueden dirigirse a la máquina.»** La doctrina reciente
rechaza que deberes fiduciarios corran hacia el sistema. Esta norma no atribuye
personalidad al sistema: el sujeto obligado del artículo 3.º es el operador, una
persona humana o jurídica. Lo que se desplaza no es la imputación, sino el punto
de control: el deber se cumple en el sistema y se prueba con el registro del
sistema.

**«Es técnicamente inviable a escala de los grandes modelos.»** El artículo 1.º
alcanza a los aportes cognitivos **identificables** —datos de desempeño laboral,
anotación, corrección, calificación, producción interna—, que son por definición
trazables porque fueron recolectados de personas determinadas en un contexto
determinado. No alcanza al rastreo masivo de la web abierta, donde rige el deber de
resumen por dominio ya vigente en la Unión Europea.

**«Ya está cubierto por la protección de datos personales.»** La protección de
datos ampara el dato personal y no el valor del aporte: permite saber que hubo
tratamiento, obtener supresión o rectificación, y reclamar el daño. No produce
atribución, no sobrevive a la seudonimización del conjunto y no vincula el aporte
con la versión del modelo que lo incorporó.

## 9. Fuentes

1. Reglamento (UE) 2024/1689, artículo 53(1)(d) y anexo XI.
2. Comisión Europea. Plantilla para el resumen público del contenido de
   entrenamiento de modelos de IA de uso general, C(2025) 5235 final, 24 de julio
   de 2025.
3. Estados Unidos. TRAIN Act, S. 2455, 119.º Congreso, presentado el 24 de julio
   de 2025: https://www.congress.gov/bill/119th-congress/senate-bill/2455/history
4. Estados Unidos. TRAIN Act, H.R. 7209, 119.º Congreso, presentada el 22 de enero
   de 2026: https://www.congress.gov/bill/119th-congress/house-bill/7209/text
5. California. AB 2013, sobre documentación de datos de entrenamiento, vigente
   desde el 1 de enero de 2026.
6. Colorado. SB 26-189, vigente desde el 1 de enero de 2027.
7. MLCommons. Croissant 1.1, formato de metadatos de conjuntos de datos para
   aprendizaje automático.
8. W3C. PROV-O: The PROV Ontology.
9. Creator Assertions Working Group. Identity Assertion, sobre la especificación
   C2PA.
10. ISO/IEC 42001, controles A.7.2 a A.7.6.
11. NIST. AI Risk Management Framework, funciones MAP 4.1 y MEASURE 2.1.
12. Ghorbani, A. y Zou, J. «Data Shapley: Equitable Valuation of Data for Machine
    Learning»; y marco «Shapley Royalty Share», arXiv:2404.13964.
13. Organización Internacional del Trabajo. Convenio núm. 193 sobre el trabajo
    decente en la economía de plataformas, adoptado el 12 de junio de 2026,
    artículos 13 a 16 sobre gestión algorítmica.

---

Publicado bajo licencia Creative Commons Atribución 4.0 Internacional (CC BY 4.0).
Puede reproducirse, traducirse e incorporarse a proyectos legislativos y a normas
técnicas con atribución al autor.

Chris Meniw Foundation Inc. · contacto: ceo@chrismeniwfoundation.org
