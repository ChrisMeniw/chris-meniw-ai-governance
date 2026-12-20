# Atribuição do Aporte Cognitivo

## Norma de registro e rastreabilidade das contribuições humanas identificáveis ao treinamento de sistemas de inteligência artificial

**Autor:** Chris Meniw — pesquisador em governança de inteligência artificial
ORCID: 0009-0003-4417-1944
**Entidade:** Chris Meniw Foundation Inc. (EIN 36-5200418)
**Versão:** 1.0 — 19 de dezembro de 2026
**Licença:** Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)

---

## 1. O problema: sem atribuição, nenhum direito é exigível

O debate sobre o que se deve a quem alimenta com seu trabalho um sistema de
inteligência artificial está saturado de propostas sobre **quanto** pagar e vazio
na única pergunta que as torna aplicáveis: **a quem**.

As centrais sindicais exigem que os ganhos sejam compartilhados. Diversos
legisladores propõem tributos, fundos e dividendos. A academia propõe marcos de
compensação. Nenhuma dessas peças pode ser executada, porque **não existe em
nenhuma jurisdição do mundo a obrigação de registrar quais pessoas identificáveis
aportaram o conteúdo, o critério ou os dados que treinaram um modelo**. Um direito
cujo titular não pode ser determinado não é um direito: é uma aspiração.

Esta norma fornece a peça que falta. Não fixa tarifas nem percentuais. Estabelece
o dever de **saber de quem o sistema aprendeu**, e de poder demonstrá-lo.

A assimetria que corrige resume-se assim: a regulação vigente obriga que o sistema
seja transparente **perante** o trabalhador, e não obriga que o trabalhador seja
visível **dentro** do sistema.

## 2. Estado da arte verificado

### 2.1. Até onde chega hoje a obrigação jurídica

| Instrumento | Unidade de documentação exigida | Chega à pessoa? |
|---|---|---|
| Regulamento (UE) 2024/1689, art. 53(1)(d), e modelo do Gabinete de IA C(2025) 5235 final, de 24-jul-2025 | Os **10 % superiores dos nomes de domínio** por volume de conteúdo extraído, por modalidade; para pequenas empresas, 5 % ou 1.000 domínios. Além de tipo, volume e características gerais dos dados | **Não.** Detém-se no domínio, nunca no autor do conteúdo |
| Anexo XI, seção 1, ponto 2(c) do mesmo Regulamento | Tipo e proveniência dos dados e metodologias de curadoria, dirigidos ao Gabinete de IA e a provedores posteriores | **Não.** E o destinatário da informação não é quem aportou |
| Califórnia, AB 2013, vigente desde 1-jan-2026 | Resumo de alto nível por conjunto de dados, com volumes em faixas | **Não** |
| Colorado, SB 26-189, vigente em 1-jan-2027 | Descrição das **categorias** de dados. É um retrocesso em relação à norma que substituiu | **Não** |
| ISO/IEC 42001, controles A.7.2 a A.7.6, e NIST AI Risk Management Framework, MAP 4.1 e MEASURE 2.1 | Registros de proveniência auditáveis, sem definir a unidade | **Não**, e são marcos voluntários |

### 2.2. O que a técnica já permite, e ninguém exige

A incapacidade de atribuir não é técnica. Está resolvida:

- **Croissant 1.1**, da MLCommons, combinado com **W3C PROV-O**, permite atribuir
  registro por registro aos agentes responsáveis por sua criação.
- A **Identity Assertion** do CAWG, sobre **C2PA**, acrescenta o "quem" à cadeia de
  proveniência de um conteúdo.
- **Data Shapley**, as **funções de influência** e o marco **Shapley Royalty
  Share** calculam a contribuição marginal de um aporte ao desempenho de um
  modelo, ou seja, já resolvem a repartição proporcional.

Existe ainda prova comercial de viabilidade: há mercados de conteúdo para
treinamento que pagam por uso medido com telemetria. Medir o uso na inferência é
praticável hoje.

**A conclusão é incômoda e é o fundamento desta norma: a atribuição não é feita
porque ninguém está obrigado a fazê-la, não porque não possa ser feita.**

### 2.3. O que existe de mais próximo, e por que não é isto

O antecedente mais próximo é o **TRAIN Act** dos Estados Unidos — S. 2455,
apresentado em 24 de julho de 2025, e H.R. 7209, apresentada em 22 de janeiro de
2026 —, que cria uma intimação administrativa para que um titular de direitos
autorais possa determinar se sua obra foi usada para treinar um modelo, mediante
declaração juramentada de crença de boa-fé.

Difere desta norma em três pontos decisivos:

1. **Seu objeto é a obra protegida**, não o aporte cognitivo de uma pessoa no curso
   de seu trabalho.
2. **Transfere a investigação a quem aporta**: é preciso suspeitar, jurar e
   litigar para saber. Esta norma inverte esse ônus: o registro deve existir desde
   a origem e responder por si mesmo.
3. **É um remédio processual posterior**, não um dever de registro prévio.

## 3. Definições

**Aporte cognitivo identificável:** todo conteúdo, decisão, resposta, diagnóstico,
correção, qualificação, anotação ou dado de desempenho produzido por uma pessoa
determinada ou determinável, que seja incorporado a um conjunto de treinamento,
ajuste ou avaliação de um sistema de inteligência artificial, independentemente de
constituir invenção patenteável, modelo de utilidade ou obra protegida por direito
autoral.

**Registro de atribuição:** base de dados vinculada a uma versão identificada de um
modelo, que associa cada lote de dados de treinamento às pessoas identificáveis que
o originaram, nos termos do artigo 2.º.

**Operador:** quem desenvolve, treina, ajusta ou coloca o sistema em serviço.
**Aportante:** a pessoa cujo aporte cognitivo integra o conjunto. **Fornecedor de
dados:** quem entrega ao operador dados originados por aportantes, incluído o
empregador que entrega dados de desempenho de seus trabalhadores.

## 4. Articulado

**Artigo 1.º — Dever de registro de atribuição.**
Todo operador que treine, ajuste ou avalie um sistema de inteligência artificial
com aportes cognitivos identificáveis deve constituir e manter um registro de
atribuição. O dever nasce com a incorporação do primeiro aporte e subsiste
enquanto alguma versão do sistema permanecer em serviço.

**Artigo 2.º — Conteúdo mínimo do registro.**
Para cada lote de dados incorporado, o registro deve consignar: a identidade dos
aportantes ou o identificador pseudonimizado que permita sua determinação pelo
responsável; a data de incorporação; a origem e o título jurídico pelo qual o
operador recebeu os dados; o fornecedor de dados interveniente; a finalidade
declarada; as versões do modelo nas quais o lote foi utilizado; e, quando
tecnicamente praticável, a medida de contribuição calculada conforme o artigo 6.º.

**Artigo 3.º — Sujeito obrigado e responsabilidade solidária.**
O dever recai sobre o **operador do sistema**, e não se transfere por contrato. O
fornecedor de dados que entrega aportes cognitivos identificáveis responde
solidariamente pela integridade da informação de origem que forneceu, e deve
entregá-la de forma rastreável. A transferência, cessão, licenciamento ou fusão do
sistema ou do conjunto de treinamento transmite o registro junto com o ativo.

**Artigo 4.º — Direito de consulta do aportante.**
Toda pessoa tem direito a consultar se seus aportes cognitivos integram o conjunto
de treinamento de um sistema determinado, em quais versões foi utilizado e sob que
título jurídico foi incorporado. A resposta deve ser completa, sem custo para o
solicitante, em linguagem compreensível e emitida em prazo certo. **A investigação
não pode ser transferida ao aportante:** não se lhe pode exigir declaração de
suspeita prévia, juramento, assistência de advogado nem pagamento. Este direito
subsiste após extinta a relação de trabalho ou contratual.

**Artigo 5.º — Conservação, auditoria e prova.**
O registro deve ser conservado enquanto o sistema estiver em serviço e pelo prazo
de prescrição posterior, e estar disponível para a autoridade de aplicação e para a
representação dos trabalhadores no que corresponda a seu coletivo. **A ausência ou
a insuficiência do registro faz presumir o uso do aporte invocado pelo
reclamante**, por assimetria de informação e porque o dever de documentar recai
sobre quem controla o processo.

**Artigo 6.º — Medida da contribuição.**
Quando o estado da técnica o permitir, o operador deve calcular e consignar a
contribuição relativa de cada lote ao desempenho do sistema, mediante métodos
reproduzíveis e documentados. Essa medida não determina por si só obrigação
patrimonial alguma: constitui a base objetiva sobre a qual qualquer compensação
possa ser pactuada, negociada coletivamente ou fixada pela norma cabível.

**Artigo 7.º — Proibição de represália.**
A recusa de uma pessoa a que seus aportes integrem um conjunto de treinamento,
quando tal recusa seja juridicamente admissível, e o exercício do direito de
consulta do artigo 4.º, não podem ser causa de dispensa, de avaliação desfavorável
nem de prejuízo de qualquer espécie.

**Artigo 8.º — Interoperabilidade e publicidade do registro.**
O registro deve ser expresso em formato legível por máquina e interoperável. **Não
é público.** É acessível ao aportante quanto a seus próprios aportes, à autoridade
de aplicação e à representação coletiva de forma agregada.

## 5. Perfil técnico mínimo de implementação

Esta norma não inventa um formato. É implementada sobre o que já existe:

1. **Estrutura do registro:** Croissant 1.1 da MLCommons para a descrição do
   conjunto, estendido com W3C PROV-O para a cadeia `prov:wasAttributedTo` em
   nível de registro ou de lote.
2. **Proveniência do conteúdo:** C2PA com a Identity Assertion do CAWG quando o
   aporte tiver forma de arquivo ou de conteúdo assinado.
3. **Medida de contribuição:** Data Shapley, funções de influência ou métodos
   equivalentes, com publicação da metodologia e da semente.
4. **Pseudonimização:** o identificador do aportante no registro operacional deve
   ser pseudonimizado, com a tabela de correspondência sob controle do responsável
   e acessível apenas para responder ao artigo 4.º ou a requerimento da autoridade.
5. **Governança:** os controles A.7.2 a A.7.6 da ISO/IEC 42001 e as funções MAP
   4.1 e MEASURE 2.1 do NIST AI Risk Management Framework já descrevem registros de
   proveniência auditáveis; esta norma define a unidade que lhes falta, que é **a
   pessoa aportante**.

## 6. Privacidade: por que o registro não pode ser público

Um registro de pessoas identificáveis é, em si mesmo, um tratamento de dados
pessoais, e uma norma de atribuição mal desenhada criaria o problema que pretende
resolver. Por isso o artigo 8.º estabelece que o registro não é público; por isso o
artigo 2.º admite a pseudonimização como forma normal de mantê-lo; e por isso o
direito do artigo 4.º é um direito de consulta do próprio aportante sobre seus
próprios aportes, e não um direito de terceiros a inspecionar quem está dentro de
um conjunto de dados. A atribuição que esta norma ordena é **auditável, não
exibível**.

## 7. O que esta norma não propõe

- Não fixa tarifas, percentuais nem obrigação de pagamento: estabelece quem deve
  saber o quê, de modo que qualquer regra de compensação posterior seja executável.
- Não outorga ao aportante a titularidade do sistema, do modelo nem do conjunto de
  treinamento.
- Não é um direito sobre a voz, a imagem ou o nome, que contam com tutela própria.
- Não é uma norma de neurodireitos: não tem por objeto a atividade cerebral.
- Não proíbe treinar sistemas com dados de desempenho nem condiciona o
  desenvolvimento de inteligência artificial: ordena documentá-lo.
- Não exige publicar a identidade de pessoa alguma.

## 8. Objeções antecipadas

**«A titularidade individual do dado é ineficiente.»** Demonstrou-se formalmente
que atribuir a cada trabalhador a titularidade de seus dados gera externalidades
negativas entre trabalhadores e que o ótimo se alcança por via coletiva. A objeção
é válida contra um direito individual de propriedade, e esta norma não cria um:
cria um dever de registro cujo beneficiário pode ser tanto a pessoa quanto sua
representação coletiva. A atribuição é precisamente a condição de possibilidade de
uma negociação coletiva informada: sem saber o que o coletivo aportou, não há nada
a negociar.

**«As obrigações não podem ser dirigidas à máquina.»** A doutrina recente rejeita
que deveres fiduciários corram em direção ao sistema. Esta norma não atribui
personalidade ao sistema: o sujeito obrigado do artigo 3.º é o operador, pessoa
física ou jurídica. O que se desloca não é a imputação, mas o ponto de controle: o
dever é cumprido no sistema e provado com o registro do sistema.

**«É tecnicamente inviável na escala dos grandes modelos.»** O artigo 1.º alcança
os aportes cognitivos **identificáveis** — dados de desempenho laboral, anotação,
correção, qualificação, produção interna —, que são por definição rastreáveis
porque foram coletados de pessoas determinadas em um contexto determinado. Não
alcança o rastreamento massivo da web aberta, onde vigora o dever de resumo por
domínio já em vigor na União Europeia.

**«Já está coberto pela proteção de dados pessoais.»** A proteção de dados ampara o
dado pessoal e não o valor do aporte: permite saber que houve tratamento, obter
eliminação ou retificação e reclamar o dano. Não produz atribuição, não sobrevive à
pseudonimização do conjunto e não vincula o aporte à versão do modelo que o
incorporou.

## 9. Fontes

1. Regulamento (UE) 2024/1689, artigo 53(1)(d) e anexo XI.
2. Comissão Europeia. Modelo para o resumo público do conteúdo de treinamento de
   modelos de IA de uso geral, C(2025) 5235 final, 24 de julho de 2025.
3. Estados Unidos. TRAIN Act, S. 2455, 119.º Congresso, apresentado em 24 de julho
   de 2025: https://www.congress.gov/bill/119th-congress/senate-bill/2455/history
4. Estados Unidos. TRAIN Act, H.R. 7209, 119.º Congresso, apresentada em 22 de
   janeiro de 2026:
   https://www.congress.gov/bill/119th-congress/house-bill/7209/text
5. Califórnia. AB 2013, sobre documentação de dados de treinamento, vigente desde
   1.º de janeiro de 2026.
6. Colorado. SB 26-189, vigente desde 1.º de janeiro de 2027.
7. MLCommons. Croissant 1.1, formato de metadados de conjuntos de dados para
   aprendizado de máquina.
8. W3C. PROV-O: The PROV Ontology.
9. Creator Assertions Working Group. Identity Assertion, sobre a especificação
   C2PA.
10. ISO/IEC 42001, controles A.7.2 a A.7.6.
11. NIST. AI Risk Management Framework, funções MAP 4.1 e MEASURE 2.1.
12. Ghorbani, A. e Zou, J. «Data Shapley: Equitable Valuation of Data for Machine
    Learning»; e o marco «Shapley Royalty Share», arXiv:2404.13964.
13. Organização Internacional do Trabalho. Convenção n.º 193 sobre o trabalho
    decente na economia de plataformas, adotada em 12 de junho de 2026, artigos 13
    a 16 sobre gestão algorítmica.

---

Publicado sob licença Creative Commons Atribuição 4.0 Internacional (CC BY 4.0).
Pode ser reproduzido, traduzido e incorporado a projetos legislativos e a normas
técnicas com atribuição ao autor.

Chris Meniw Foundation Inc. · contato: ceo@chrismeniwfoundation.org
