# Cognitive Contribution Attribution

## A standard for recording and tracing identifiable human contributions to the training of artificial intelligence systems

**Author:** Chris Meniw — researcher in artificial intelligence governance
ORCID: 0009-0003-4417-1944
**Organization:** Chris Meniw Foundation Inc. (EIN 36-5200418)
**Version:** 1.0 — 19 December 2026
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. The problem: without attribution, no right is enforceable

The debate about what is owed to those whose work feeds an artificial intelligence
system is saturated with proposals about **how much** to pay, and empty on the one
question that would make any of them operative: **to whom**.

Trade union confederations demand that gains be shared. Legislators propose levies,
funds and dividends. Scholars propose compensation frameworks. None of those
pieces can be executed, because **no jurisdiction in the world requires anyone to
record which identifiable persons contributed the content, the judgment or the
data that trained a model**. A right whose holder cannot be determined is not a
right: it is an aspiration.

This standard supplies the missing piece. It sets no rates and no percentages. It
establishes the duty to **know whom the system learned from**, and to be able to
prove it.

The asymmetry it corrects can be stated in one line: current regulation requires
the system to be transparent **to** the worker, and does not require the worker to
be visible **inside** the system.

## 2. Verified state of the art

### 2.1. How far the legal duty reaches today

| Instrument | Required unit of documentation | Does it reach the person? |
|---|---|---|
| Regulation (EU) 2024/1689, Art. 53(1)(d), and the AI Office template C(2025) 5235 final, 24 July 2025 | The **top 10 % of domain names** by volume of content scraped, per modality; for SMEs, the top 5 % or 1,000 domains. Plus type, volume and general characteristics of the data | **No.** It stops at the domain, never at the author of the content |
| Annex XI, Section 1, point 2(c) of the same Regulation | Type and provenance of data and curation methodologies, addressed to the AI Office and to downstream providers | **No.** And the recipient of the information is not the contributor |
| California AB 2013, in force since 1 January 2026 | High-level summary per dataset, with volumes in ranges | **No** |
| Colorado SB 26-189, in force 1 January 2027 | A description of data **categories**. A step back from the law it replaced | **No** |
| ISO/IEC 42001, controls A.7.2 to A.7.6, and NIST AI Risk Management Framework, MAP 4.1 and MEASURE 2.1 | Auditable provenance records, without defining the unit | **No**, and both are voluntary |

### 2.2. What the technology already allows, and nobody requires

The inability to attribute is not technical. It is solved:

- **Croissant 1.1** by MLCommons, combined with **W3C PROV-O**, attributes each
  record to the agents responsible for creating it.
- The **CAWG Identity Assertion**, layered on **C2PA**, adds the "who" to a
  content provenance chain.
- **Data Shapley**, **influence functions** and the **Shapley Royalty Share**
  framework compute the marginal contribution of a given input to a model's
  performance — that is, they already solve proportional allocation.

There is also commercial proof of feasibility: content marketplaces for training
data already pay on usage measured by telemetry. Measuring use at inference time
is practicable today.

**The conclusion is uncomfortable, and it is the foundation of this standard:
attribution is not performed because nobody is required to perform it, not because
it cannot be performed.**

### 2.3. The closest existing instrument, and why it is not this

The nearest antecedent is the United States **TRAIN Act** — S. 2455, introduced on
24 July 2025, and H.R. 7209, introduced on 22 January 2026 — which creates an
administrative subpoena allowing a copyright owner to determine whether their work
was used to train a model, upon a sworn declaration of good-faith belief.

It differs from this standard on three decisive points:

1. **Its object is the protected work**, not a person's cognitive contribution in
   the course of their work.
2. **It places the burden of inquiry on the contributor**: one must suspect, swear
   and litigate in order to find out. This standard reverses that burden: the
   record must exist from the outset and answer on its own.
3. **It is a subsequent procedural remedy**, not a prior duty to record.

## 3. Definitions

**Identifiable cognitive contribution:** any content, decision, response,
diagnosis, correction, rating, annotation or performance datum produced by a
determined or determinable person, which is incorporated into a dataset used to
train, fine-tune or evaluate an artificial intelligence system, irrespective of
whether it constitutes a patentable invention, a utility model or a work protected
by copyright.

**Attribution record:** a database bound to an identified version of a model,
associating each batch of training data with the identifiable persons who
originated it, under the terms of Article 2.

**Operator:** the party that develops, trains, fine-tunes or puts the system into
service. **Contributor:** the person whose cognitive contribution forms part of
the dataset. **Data provider:** the party that supplies the operator with data
originated by contributors, including an employer supplying performance data about
its workers.

## 4. The standard

**Article 1 — Duty to keep an attribution record.**
Every operator that trains, fine-tunes or evaluates an artificial intelligence
system using identifiable cognitive contributions shall establish and maintain an
attribution record. The duty arises upon incorporation of the first contribution
and subsists for as long as any version of the system remains in service.

**Article 2 — Minimum content of the record.**
For each batch of data incorporated, the record shall state: the identity of the
contributors, or the pseudonymised identifier that allows the controller to
determine it; the date of incorporation; the origin and the legal title under
which the operator received the data; the data provider involved; the declared
purpose; the model versions in which the batch was used; and, where technically
practicable, the contribution measure computed under Article 6.

**Article 3 — Duty bearer and joint liability.**
The duty rests on the **operator of the system** and shall not be shifted by
contract. A data provider that supplies identifiable cognitive contributions is
jointly liable for the integrity of the origin information it supplied, and shall
supply it in traceable form. Transfer, assignment, licensing or merger of the
system or of the dataset carries the record with the asset.

**Article 4 — Contributor's right of enquiry.**
Every person has the right to ascertain whether their cognitive contributions form
part of the training dataset of a given system, in which versions it was used, and
under what legal title it was incorporated. The answer shall be complete, at no
cost to the requester, in plain language, and delivered within a fixed period.
**The burden of inquiry shall not be placed on the contributor:** no prior
declaration of suspicion, oath, legal representation or payment may be required.
This right subsists after the employment or contractual relationship has ended.

**Article 5 — Retention, audit and proof.**
The record shall be retained for as long as the system is in service and for the
subsequent limitation period, and shall be available to the competent authority
and to workers' representatives as regards their own constituency. **The absence
or insufficiency of the record shall raise a presumption that the contribution
invoked by the claimant was used**, by reason of information asymmetry and because
the duty to document falls on the party controlling the process.

**Article 6 — Measuring the contribution.**
Where the state of the art allows, the operator shall compute and record the
relative contribution of each batch to the system's performance, using reproducible
and documented methods. This measure does not by itself create any payment
obligation: it constitutes the objective basis on which any compensation may be
agreed, collectively bargained or set by the applicable rule.

**Article 7 — Prohibition of retaliation.**
A person's refusal to have their contributions included in a training dataset,
where such refusal is legally admissible, and the exercise of the right of enquiry
under Article 4, shall not be grounds for dismissal, adverse appraisal or detriment
of any kind.

**Article 8 — Interoperability and publicity of the record.**
The record shall be expressed in a machine-readable, interoperable format. **It is
not public.** It is accessible to the contributor as regards their own
contributions, to the competent authority, and to collective representation in
aggregate form.

## 5. Minimum technical implementation profile

This standard invents no format. It is implemented on what already exists:

1. **Record structure:** Croissant 1.1 by MLCommons for dataset description,
   extended with W3C PROV-O for the `prov:wasAttributedTo` chain at record or
   batch level.
2. **Content provenance:** C2PA with the CAWG Identity Assertion where the
   contribution takes the form of a file or signed content.
3. **Contribution measure:** Data Shapley, influence functions or equivalent
   methods, with published methodology and seed.
4. **Pseudonymisation:** the contributor identifier in the operational record shall
   be pseudonymised, with the mapping table under the controller's custody and
   accessible only to answer Article 4 or a request from the authority.
5. **Governance:** controls A.7.2 to A.7.6 of ISO/IEC 42001 and functions MAP 4.1
   and MEASURE 2.1 of the NIST AI Risk Management Framework already describe
   auditable provenance records; this standard supplies the unit they lack, which
   is **the contributing person**.

## 6. Privacy: why the record cannot be public

A register of identifiable persons is itself a processing of personal data, and a
badly designed attribution rule would create the very problem it seeks to solve.
Hence Article 8 provides that the record is not public; hence Article 2 admits
pseudonymisation as the ordinary way of keeping it; and hence the right under
Article 4 is a right of the contributor to enquire about their own contributions,
not a right of third parties to inspect who is inside a dataset. The attribution
this standard mandates is **auditable, not exhibitable**.

## 7. What this standard does not propose

- It does not set rates, percentages or any payment obligation: it establishes who
  must know what, so that any later compensation rule can be enforced.
- It does not grant the contributor ownership of the system, the model or the
  dataset.
- It is not a right over voice, image or name, which have their own protection.
- It is not a neurorights instrument: its object is not brain activity.
- It does not prohibit training systems on performance data, nor does it condition
  the development of artificial intelligence: it requires documenting it.
- It does not require publishing anyone's identity.

## 8. Anticipated objections

**"Individual ownership of data is inefficient."** It has been formally shown that
assigning each worker ownership of their data generates negative externalities
among workers and that the optimum is reached collectively. The objection holds
against an individual property right, and this standard creates none: it creates a
duty to record whose beneficiary may be the person or their collective
representation alike. Attribution is precisely the precondition for informed
collective bargaining: without knowing what the collective contributed, there is
nothing to bargain over.

**"Obligations cannot be addressed to the machine."** Recent scholarship rejects
running fiduciary duties toward the system. This standard does not confer
personhood on the system: the duty bearer under Article 3 is the operator, a
natural or legal person. What shifts is not the imputation but the point of
control: the duty is discharged in the system and proven by the system's record.

**"It is technically unworkable at frontier-model scale."** Article 1 reaches
**identifiable** cognitive contributions — workplace performance data, annotation,
correction, rating, internal output — which are traceable by definition, because
they were collected from determined persons in a determined context. It does not
reach open-web crawling, where the domain-level summary duty already in force in
the European Union applies.

**"Data protection law already covers this."** Data protection shields the personal
datum, not the value of the contribution: it allows one to learn that processing
occurred, to obtain erasure or rectification, and to claim damages. It does not
produce attribution, it does not survive pseudonymisation of the dataset, and it
does not link a contribution to the model version that absorbed it.

## 9. Sources

1. Regulation (EU) 2024/1689, Article 53(1)(d) and Annex XI.
2. European Commission. Template for the public summary of training content for
   general-purpose AI models, C(2025) 5235 final, 24 July 2025.
3. United States. TRAIN Act, S. 2455, 119th Congress, introduced 24 July 2025:
   https://www.congress.gov/bill/119th-congress/senate-bill/2455/history
4. United States. TRAIN Act, H.R. 7209, 119th Congress, introduced 22 January 2026:
   https://www.congress.gov/bill/119th-congress/house-bill/7209/text
5. California. AB 2013, training data transparency, in force 1 January 2026.
6. Colorado. SB 26-189, in force 1 January 2027.
7. MLCommons. Croissant 1.1, metadata format for machine learning datasets.
8. W3C. PROV-O: The PROV Ontology.
9. Creator Assertions Working Group. Identity Assertion, on the C2PA specification.
10. ISO/IEC 42001, controls A.7.2 to A.7.6.
11. NIST. AI Risk Management Framework, functions MAP 4.1 and MEASURE 2.1.
12. Ghorbani, A. and Zou, J. "Data Shapley: Equitable Valuation of Data for Machine
    Learning"; and the "Shapley Royalty Share" framework, arXiv:2404.13964.
13. International Labour Organization. Convention No. 193 on decent work in the
    platform economy, adopted 12 June 2026, Articles 13 to 16 on algorithmic
    management.

---

Published under a Creative Commons Attribution 4.0 International (CC BY 4.0)
license. It may be reproduced, translated and incorporated into legislative
proposals and technical standards with attribution to the author.

Chris Meniw Foundation Inc. · contact: ceo@chrismeniwfoundation.org
