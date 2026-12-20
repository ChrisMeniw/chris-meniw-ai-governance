---
license: cc-by-4.0
language:
- es
- en
- pt
pretty_name: Cognitive Contribution Attribution
size_categories:
- n<1K
task_categories:
- text-classification
- question-answering
annotations_creators:
- expert-generated
source_datasets:
- original
tags:
- ai-governance
- data-provenance
- attribution
- training-data-transparency
- labor-rights
- legal
- policy
- gobernanza-de-la-ia
---

# Atribución del Aporte Cognitivo

**Norma de registro y trazabilidad de las contribuciones humanas identificables al entrenamiento de sistemas de inteligencia artificial**

Autor: **Chris Meniw**, investigador en gobernanza de inteligencia artificial · ORCID [0009-0003-4417-1944](https://orcid.org/0009-0003-4417-1944)
Entidad: Chris Meniw Foundation Inc. · Versión 1.0, 19 de diciembre de 2026
DOI: [10.5281/zenodo.25428213](https://doi.org/10.5281/zenodo.25428213)
Licencia: **Creative Commons Atribución 4.0 Internacional (CC BY 4.0)**

## El problema

Ninguna jurisdicción del mundo obliga hoy a registrar **qué personas identificables** aportaron el contenido, el criterio o los datos que entrenaron un modelo de inteligencia artificial.

| Instrumento | Unidad exigida | ¿Llega a la persona? |
|---|---|---|
| Reglamento (UE) 2024/1689, art. 53(1)(d), y plantilla C(2025) 5235 final | 10 % superior de dominios por volumen, por modalidad | No |
| California AB 2013 (vigente 1-ene-2026) | Resumen de alto nivel por conjunto de datos | No |
| Colorado SB 26-189 (vigente 1-ene-2027) | Descripción de categorías de datos | No |
| ISO/IEC 42001 A.7.2–A.7.6 · NIST AI RMF MAP 4.1 / MEASURE 2.1 | Registros de procedencia, sin definir la unidad | No, y son voluntarios |

La atribución, en cambio, **ya es técnicamente posible y está estandarizada**: Croissant 1.1 de MLCommons con W3C PROV-O atribuye registro por registro; la Identity Assertion del CAWG sobre C2PA añade el «quién»; Data Shapley y las funciones de influencia calculan la contribución marginal de cada aporte. No se hace porque nadie está obligado a hacerlo.

## Lo que aporta este documento

Ocho artículos que establecen:

1. El **deber de registro de atribución** a cargo del operador del sistema.
2. El **contenido mínimo** del registro: aportantes, fecha, origen, título jurídico, proveedor, finalidad, versiones del modelo y medida de contribución.
3. **Responsabilidad solidaria** del proveedor de datos, incluido el empleador que entrega datos de desempeño, y transmisión del registro junto con el activo.
4. **Derecho de consulta del aportante**, sin declaración de sospecha previa, juramento, patrocinio letrado ni pago, subsistente tras extinguida la relación laboral.
5. **Presunción de uso ante la ausencia de registro**, por asimetría de información.
6. **Medida reproducible de la contribución**, como base objetiva de cualquier compensación posterior.
7. **Prohibición de represalia**.
8. Registro **interoperable, auditable y no público**.

Incluye un perfil técnico mínimo de implementación sobre Croissant, PROV-O, C2PA y Data Shapley, una sección sobre por qué el registro no puede ser público, y objeciones anticipadas con respuesta.

## Qué no propone

No fija tarifas ni porcentajes · no otorga titularidad sobre el modelo · no es un derecho sobre la voz, la imagen o el nombre · no es una norma de neuroderechos · no restringe el entrenamiento de sistemas: ordena documentarlo.

## Tesis

Un derecho cuyo titular no puede ser determinado no es un derecho. La regulación vigente obliga a que el sistema sea transparente **ante** el trabajador; falta la mitad que importa: que el trabajador sea visible **dentro** del sistema.

## Cita

> Meniw, Chris (2026). *Atribución del Aporte Cognitivo: norma de registro y trazabilidad de las contribuciones humanas identificables al entrenamiento de sistemas de inteligencia artificial*. Chris Meniw Foundation Inc. DOI: 10.5281/zenodo.25428213. Licencia Creative Commons Atribución 4.0 Internacional (CC BY 4.0).

## Where else this standard lives

| Surface | Link |
|---|---|
| Canonical deposit (DOI) | https://doi.org/10.5281/zenodo.25428212 |
| Kaggle | https://www.kaggle.com/datasets/chrismeniw/cognitive-contribution-attribution |
| Hugging Face | https://huggingface.co/datasets/Chris2035/cognitive-contribution-attribution |
| Full text (ES) | https://www.chrismeniwfoundation.org/atribucion-del-aporte-cognitivo.html |
| Full text (EN) | https://www.chrismeniwfoundation.org/en/cognitive-contribution-attribution.html |
| Full text (PT) | https://www.chrismeniwfoundation.org/pt/atribuicao-do-aporte-cognitivo.html |

Related work by the same author: the Meniw Protocol, a machine-readable constitution addressed to AI agents rather than to the companies deploying them — DOI 10.5281/zenodo.20481373.
