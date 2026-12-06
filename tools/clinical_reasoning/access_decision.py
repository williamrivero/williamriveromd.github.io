"""Individualized access decision after stabilization of catheter infection."""
def enrich(case):
    case['title'] = 'Catheter infection and no funds for access: how does the team choose?'
    case['skill'] = 'Control the infection, compare feasible access pathways, and agree on an owned, funded next step.'
    case['opening'] = case['opening'].replace('while a fistula matures.', 'while a fistula created 12 weeks ago remains unusable. The family cannot afford further procedures and has already delayed the access review.')
    case['stages'][2] = (*case['stages'][2][:4], case['stages'][2][4] + ' After source control and inpatient assessment, follow-up cultures clear and the treating team establishes a monitored dialysis bridge. He is now stable enough for a joint permanent-access discussion; this later discussion must not be mistaken for permission to delay emergency infection treatment.')
    extra = [
    ('Plan beyond the next catheter', 'What should the multidisciplinary team establish before recommending an access?', [
      ('Recommend a new fistula solely because it has the lowest purchase cost.', 'Upfront cost does not capture maturation failure, repeat procedures, catheter exposure or this patient’s anatomy and goals.'),
      ('Compare existing-fistula salvage, a new fistula, a graft and PD using anatomy, likely usability, cardiac risk, patient preference and confirmed services/funding.', 'A life-plan approach includes a bridge and fallback, not just an operation. Assess central outflow and preserve future sites where relevant.'),
      ('Retain catheter dependence indefinitely because the family has no cash today.', 'Inability to pay identifies an urgent access and support problem. It does not establish that indefinite catheter use is the best clinical option.')], 1,
      'Duplex assessment and the access specialist identify a potentially correctable outflow stenosis in the immature fistula. His ejection fraction is 35%; the team reviews cardiac symptoms and the anticipated access flow burden. A public service may offer salvage, but acceptance, date and coverage still need verification. A graft could be considered if fistula salvage is unlikely to provide usable access; stock, technique-specific cannulation timing and total maintenance burden are not yet confirmed. PD feasibility, home support and supply/training access have not been assessed. He currently prefers center HD but is willing to discuss alternatives.'),
    ('Choose and fund a provisional course', 'The public access team now confirms a funded assessment/intervention slot within 72 hours after infection control. What should the case conference recommend?', [
      ('Automatically choose a graft because it may be usable sooner than a new fistula.', 'Graft timing and suitability are technique- and patient-dependent; active or recently controlled infection, confirmed availability and this salvage opportunity must be considered.'),
      ('Send the patient home with several referral slips and let the family choose which they can afford.', 'Unranked referrals transfer the decision and coordination burden to a family that has already encountered a failed pathway.'),
      ('Agree on a time-limited attempt at the assessed fistula-salvage pathway if the access team confirms suitability, with explicit checks for usability and a fallback.', 'This recommendation fits the current anatomy, patient preference and confirmed pathway; it is provisional, not a universal preference for salvage over graft or PD. Specify failure criteria, interim access surveillance and who reconvenes the team.')], 2,
      'The documented plan names the accepting access specialist, funded appointment, expected reassessment/cannulation criteria and dialysis bridge. Social work verifies what is covered and any remaining travel, imaging, medicine or repeat-procedure costs; “referred for assistance” is not recorded as “funded.” If suitability changes, the appointment fails, or the fistula remains unusable at the agreed review, the team compares a graft, another fistula site or PD using the same clinical and practical criteria. Persistent catheter use has a named review date rather than an open-ended default.')
    ]
    case['stages'][3:3] = extra
    case['sources'].append('vascular-access')
    case['links'].extend(['catheter-exposure','access-burden','pd-guide','financial','finder'])
    case['evidence'] += ' KDOQI vascular-access guidance supports an individualized kidney-failure life-plan, preserving future access options and matching access choice to the patient rather than enforcing a universal fistula-first hierarchy.'
    case['reasoning'] += ' The infection decision and long-term access decision occur at different times. The best next step is the clinically suitable pathway the team can actually deliver, with uncertainty and the consequences of failure made explicit.'
    case['handover'] += ' Add the patient’s preferred long-term pathway, accepted and funded appointment, expected usability review, bridge limits, fallback options and named coordinator.'
    case['access_options'] = [
      ('Salvage the existing fistula / consider a new fistula', 'Vessel/outflow assessment, probability and time to usable access, cardiac burden and likely repeat interventions.', 'Specialist suitability and intervention date; who confirms maturation and funds another procedure if needed.'),
      ('Arteriovenous graft', 'Anatomy, infection status, local expertise, technique-specific time to cannulation and later thrombosis/infection/intervention burden.', 'Graft availability, total procedure/follow-up costs and a real cannulation plan—not an assumed immediate-use date.'),
      ('Peritoneal dialysis', 'Patient preference, abdominal and functional suitability, home support, training and reliable supply delivery.', 'An accepting PD program, catheter/training plan, actual supply access and a safe interim dialysis arrangement.'),
      ('Catheter bridge', 'Immediate dialysis need and infection/access constraints; recurrent infection and future-site preservation.', 'A time-limited bridge with surveillance, a next-step date, and a fallback if the preferred pathway fails.')
    ]
    case['team_plan'] = [
      ('Patient and chosen care partner', 'State goals, acceptable burdens, transport constraints and informed preference; confirm understanding of alternatives.'),
      ('Nephrologist / infection team', 'Own infection control, dialysis safety, cardiac and modality assessment, and the provisional kidney-failure life-plan.'),
      ('Access surgeon / interventional specialist', 'Assess anatomy and salvage/graft/fistula feasibility, procedural risk and expected path to usable access.'),
      ('Dialysis nurse / access coordinator', 'Reconcile catheter and fistula records, track actual appointments and usability, and alert the team when milestones fail.'),
      ('Social worker / benefits or financial-assistance staff', 'Verify eligibility, acceptance and uncovered costs directly; confirm travel and follow-up feasibility rather than promise assistance.')
    ]
