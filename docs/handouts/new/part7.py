"""Top 5 Mistakes CKD Patients Make (December 1, 2026 rebuild).

Rebuilt in the new house style from the text of the old one-page PDF (downloads/wgmr-ckd-top5-mistakes-checklist.pdf,
which had no HTML source): same five commitments, same wording, credit renalcarematters.com only (no doctor name,
credentials, booking link or clinic locations). Page 2 holds write-in lines for the targets and dates the checklist
itself asks the reader to confirm."""
from common import Form, sec, box, p, steps
from refs import refs


def top5():
    f = Form('t5')
    m = dict(slug='wgmr-ckd-top5-mistakes-checklist',
             title='Top 5 Mistakes CKD Patients Make, and How to Avoid Them',
             doc_title='Top 5 CKD Mistakes Checklist',
             subject='A printable patient commitment checklist: five common, preventable mistakes in chronic kidney disease '
                     'care (stopping medicines, the wrong protein target, NSAIDs and herbal cleanses, missed dialysis, missed '
                     'follow-up) and how to avoid them.',
             keywords='CKD, chronic kidney disease, mistakes, checklist, NSAIDs, protein, dialysis, follow-up, medicines',
             guide='guides/ckd-top5-mistakes',
             tag='Patient commitment checklist', tag_color='teal', emoji='✅',
             hero_title='Top 5 Mistakes CKD Patients Make,<br>and <em>How to Avoid Them</em>',
             hero_sub='A printable companion to the guide on renalcarematters.com.<br>'
                      '<em>Print this page, post it where you will see it, and review it with your nephrologist.</em>')
    m['figure'] = dict(file='handout-ckd-top5-mistakes.png', plain_title='The Five Commitments at a Glance',
                       title='The five commitments <em>at a glance</em>', sub='One picture for the fridge door',
                       alt='Five simple pictures of the five commitments: medicines every day, the right protein, no NSAIDs or '
                           'herbal cleanses, every dialysis session, every follow-up visit',
                       cap='The five commitments in this checklist, in one picture. © renalcarematters.com')
    items = [
        ('<b>Take every prescribed medicine, every day.</b> Kidney-protecting drugs (like losartan or perindopril) work '
         'silently: feeling well means they are working, not that they can be stopped. If I have a question about a '
         'medicine, I will ask my doctor before stopping it.', 'I will not stop any medicine on my own.'),
        ('<b>Match my protein to my CKD stage.</b> I will confirm my current protein target with my nephrologist: lower '
         'before dialysis to slow progression, higher once on dialysis to prevent muscle wasting. The rule changes when I '
         'start dialysis.', 'I have confirmed my protein target.'),
        ('<b>Never take NSAIDs or herbal “cleanses” without clearance.</b> No mefenamic acid (Ponstan), ibuprofen, '
         'diclofenac, naproxen, or herbal “pang-hugas ng bato” without calling my nephrologist. For pain and fever, '
         'paracetamol is my default.', 'Paracetamol is my go-to for pain.'),
        ('<b>Attend every dialysis session, in full.</b> If I am on dialysis, I will never skip or shorten a session. If '
         'something prevents me, I will call my dialysis unit before missing, not after.', 'I will call my unit before missing.'),
        ('<b>Keep every clinic follow-up and lab test.</b> Even when I feel completely well. CKD is silent; feeling well is '
         'evidence my treatment is working, not proof that monitoring is unnecessary.', 'My next appointment is booked.'),
    ]
    rows = [t + '<div class="nh-chklist" style="margin-top:1.5mm">%s <b>%s</b></div>' % (f.c('k'), c) for t, c in items]
    page1 = (
        box('teal', '', p('These are not failures of character: they are gaps in information. Every mistake below is '
                          'common, understandable, and preventable.'))
        + sec(1, 'I commit to the following, for my kidneys and for everyone who depends on me', steps(rows), divider=False)
    )
    plan = ''.join(f.line(lab, h) for lab, h in [
        ('My kidney-protecting medicines:', 'med'), ('Questions about my medicines for my doctor:', 'q'),
        ('My protein target (confirmed with my nephrologist):', 'prot'), ('Date I confirmed it:', 'pd'),
        ('My pain and fever medicine (cleared by my doctor):', 'pain'),
        ('My dialysis unit phone (call before missing a session):', 'unit'),
        ('My next clinic appointment:', 'appt'), ('My next lab tests:', 'lab')])
    page2 = (
        sec(2, 'My plan: the details this checklist asks me to confirm', plan, divider=False)
        + box('amber', 'Remember', p('Individual recommendations vary by stage, lab values, and medications. Always consult '
                                     'your nephrologist before changing your medicines, diet, or treatment schedule. Also '
                                     'informed by the Philippine Society of Nephrology clinical practice guidelines.'))
    )
    m['disclaimer'] = ('This handout is for education only and reflects common patterns in CKD management; it does not '
                       'replace individualized advice from your own doctor or care team.')
    pages = [('Top 5 Mistakes and How to Avoid Them', page1), ('My Plan', page2)]
    return m, pages, refs('KDIGO24', 'IKIZLER')
