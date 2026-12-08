#!/usr/bin/env python3
"""Editorial-cartoon cover pages for patient handouts (Dr. Rivero asked, December 8, 2026).

Each cover = title block, the ink-and-watercolor cartoon (images/handouts/covers/cover-<slug>.jpg), the hook caption,
"The story behind the picture" (a composite Filipino case whose facts come from the handout), and an
"Inside this guide" list. Briefs and image prompts: /Handout Covers/cover-<slug>.md (Codex image generation).

    python3 docs/handouts/covers/cover_page.py --preview OUTDIR [slug ...]   # write preview PDFs, live files untouched
    python3 docs/handouts/covers/cover_page.py --apply [slug ...]             # add/refresh the cover in downloads/<slug>.html and re-render its PDF

The cover is injected right after <body ...>, so it works for every handout pipeline; --apply is idempotent
(re-running replaces the previous cover block). Rebuilding a handout from its generator drops the cover: run --apply again.
"""
import html as H
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DL = ROOT / 'downloads'
IMG = ROOT / 'images' / 'handouts' / 'covers'
START, END = '<!-- RCM-COVER:START -->', '<!-- RCM-COVER:END -->'

COVERS = {
 'wgmr-kidney-donation-philippines': dict(
    strip='Kidney Donation in the Philippines', tag='Patient guide · Donation', accent='#1f7a4d',
    title='Giving a Kidney:<br><em>Living and After Death</em>',
    sub='Who may donate in the Philippines, what the work-up involves, the real risks, and how to pledge your organs. Donation is always your free choice: you may say no at any step.',
    alt="Editorial cartoon: a woman grafts a branch from her healthy mango tree onto her brother's bare tree while a nurse steadies her ladder and a broker is turned away at the gate.",
    caption='Can you give a kidney and keep your health?',
    story=['Ramon, 46, drives a tricycle in Batangas. When his kidneys failed, dialysis three times a week kept him alive but left him gray and tired, like the bare tree. His younger sister Joy, 38, a public school teacher, asked the question in the caption: <i>can I give him a kidney and stay healthy myself?</i>',
           'Over several months Joy had blood and urine tests, scans and talks with a <b>donor advocate</b>, the nurse at the ladder, who looked after only her and reminded her she could say no at any step. A man at the hospital gate offered to “find” a paid kidney instead; Joy turned him away and told the <b>ethics committee</b>.',
           'Today Ramon is off dialysis. Joy is back in her classroom, and her <b>remaining kidney does most of the work</b>, like the thicker branch on her tree. She sees her doctor every year for blood pressure, kidney function and urine tests.'],
    inside=[('Who may give?', '21 or older, related or emotionally related, giving freely.'),
            ('Who protects the donor?', 'Your donor advocate and the ethics committee.'),
            ('Will I stay healthy?', 'The real risks in numbers, and lifelong checkups.'),
            ('Giving after death:', 'pledge at 18 or older, and tell your family.')],
    warn=('Never for sale.', 'Buying or selling a kidney is a crime in the Philippines.')),
 'wgmr-kidney-transplant-philippines': dict(
    strip='Kidney Transplant in the Philippines', tag='Patient guide · Transplant', accent='#1a6b72',
    title='Kidney Transplant<br><em>in the Philippines</em>',
    sub='The steps, the PhilHealth coverage, where to go, and how to care for a new kidney for life.',
    alt='Editorial cartoon: a kidney-shaped newcomer waves from a new house while a transplant recipient hands a stamped pass to two watchful barangay tanods, and a pomelo cart is turned back.',
    caption='The new neighbor stays as long as the pass is renewed.',
    story=['Dennis, 44, a jeepney dispatcher in Pampanga, spent two years on dialysis before his wife, Liza, gave him one of her kidneys. The new kidney is the newcomer down the street in the cartoon. The two tanods are his <b>immune system</b>, which never stops checking for strangers.',
           'His team told him a transplant is <b>a treatment, not a cure</b>. Every day at 8 in the morning and 8 at night his phone alarm rings and he takes his <b>anti-rejection medicines</b>: that is the pass. On test days his blood is drawn <b>before the morning dose</b> to check his tacrolimus level, and he gave up suha, because pomelo can push tacrolimus too high.',
           'Today Dennis is back at work. When he had a fever one evening, he <b>called his transplant team the same day</b>.'],
    inside=[('Why a transplant?', 'A longer life and more freedom than dialysis, and the six steps.'),
            ('What PhilHealth pays:', 'the transplant package and the care after it.'),
            ('Anti-rejection medicines:', 'same times every day, levels, pomelo.'),
            ('Warning signs:', 'when to call your team the same day.')],
    warn=('Never on your own.', 'Do not stop, skip or switch anti-rejection medicines without your team.')),
 'wgmr-holiday-kidney-syndrome-guide': dict(
    strip='Holiday Kidney Syndrome · Surviving Fiestas &amp; Holidays with CKD', tag='Patient education · CKD &amp; dialysis', accent='#b91c1c',
    title='Holiday Kidney<br><em>Syndrome</em>',
    sub='Surviving Filipino fiestas, Christmas, New Year and Holy Week with CKD and dialysis: eating, planning, and staying out of the ER.',
    alt='Editorial cartoon: a family enjoys Noche Buena while two exhausted kidney-shaped dishwashers drown in plates in the dirty kitchen, and the dialysis center outside is shuttered.',
    caption='Noche Buena in the dining room. Overtime in the dirty kitchen.',
    story=['Mang Berto, 63, a retired mechanic in Bulacan, has hemodialysis three times a week. At Noche Buena his family filled the table with lechon, kare-kare with bagoong, ham and fruit salad, and his apo kept refilling his plate. In the cartoon, the two dishwashers are his kidneys, and the shuttered building across the street is <b>his dialysis center, closed for the holiday</b>.',
           'Feast food is loaded with <b>salt, potassium and phosphorus</b>, and the center stayed closed for days, so his gap between sessions stretched far past normal. By the 27th he was weak and breathless, and the ER found his potassium dangerously high.',
           'This year Berto planned ahead: he <b>set his dialysis dates with his center before the holidays</b>, kept to a small portion of lechon with no bagoong, skipped the beer and the fruit trap, and stayed within his fluid allowance.'],
    inside=[('What is Holiday Kidney Syndrome?', 'The four drivers.'),
            ('The 3 danger zones', 'of the Filipino year.'),
            ('The CKD fiesta plate:', 'safe and dangerous holiday foods.'),
            ('The long holiday dialysis gap', 'and the emergency signs after a feast.')],
    warn=('Plan before the party.', 'Ask your dialysis center now about its holiday schedule.')),
 'wgmr-herbal-supplement-safety-card': dict(
    strip='Herbal and Supplement Safety Card', tag='Patient card · Supplements', accent='#1f7a4d',
    title='Herbal Remedies and <em>Supplements</em>:<br>A Kidney Safety Card',
    sub='“Natural” does not always mean safe, especially when the kidneys clear less. Show every product you take to your doctor, without fear of judgment.',
    alt='Editorial cartoon: a leaf-costume mascot hands a grandmother a free bottle while its open zipper reveals a metal robot inside, and her pharmacist granddaughter points it out.',
    caption='Natural on the outside. What’s on the inside?',
    story=['Lola Nena, 72, has chronic kidney disease and lives in Quezon City. At a mall health expo, a friendly mascot handed her free “detox” capsules and a slimming tea, and she filled a paper bag with more.',
           'Her granddaughter Camille, a pharmacist, looked the capsules up on the <b>Philippine FDA verification portal</b> and found no registration. Products like these have been found to hide <b>heavy metals</b> or herbs that scar the kidneys: the robot inside the costume.',
           'At her next checkup, Lola <b>brought the whole bag to her nephrologist</b>, who went through every bottle with her, kindly and without scolding. She keeps a list of everything she takes in her wallet now.'],
    inside=[('Products that worry kidney doctors:', 'from aristolochic acid to star fruit.'),
            ('My supplements list', 'and wallet card.'),
            ('Natural does not always mean safe:', 'how to check a product.'),
            ('Before you take anything new:', 'bring the actual bottle.')],
    warn=('Star fruit (balimbing)', 'is dangerous for people with kidney disease.')),
 'wgmr-sick-day-medicine-card': dict(
    strip='Sick-Day Medicine Card', tag='Patient card · Medicine safety', accent='#b8860b',
    title='Sick-Day Rules<br>for <em>Your Medicines</em>',
    sub='When you are vomiting, have diarrhea or a fever, or cannot eat or drink, some medicines need a pause. Make the plan with your doctor before you get sick.',
    alt='Editorial cartoon: as the tide runs out, a man and his son haul pill-shaped boats up the beach while a sick woman rests in a hammock and one boat is stranded on a kidney-shaped sandbar.',
    caption='Safe at high tide. Stranded at low tide.',
    story=['Aling Rosa, 58, sells fish in Bohol. She has diabetes and kidney disease and takes metformin, losartan and furosemide. After a fiesta, diarrhea and fever kept her from eating or drinking for two days: her body’s tide was going out, like the water in the cartoon.',
           'Months earlier, her doctor had marked a <b>sick-day plan</b> on her card. Her husband and son followed it like hauling boats in before low tide: they <b>called the doctor the same day</b> and paused the medicines marked on the card. The one they missed was the stranded boat: a neighbor’s mefenamic acid for the fever, an <b>NSAID</b> that cuts blood flow to the kidneys.',
           'Her doctor stopped it, and Rosa <b>restarted her medicines after 24 to 48 hours of eating and drinking normally</b>, as her plan said.'],
    inside=[('What counts as a sick day?', 'Vomiting, diarrhea, fever, not eating.'),
            ('The SADMANS medicines', 'to ask your doctor about.'),
            ('What to do on a sick day,', 'and when to restart.'),
            ('My sick-day plan:', 'fill it in with your doctor.')],
    warn=('Go to the ER', 'if you cannot keep fluids down or pass very little urine.')),
}



def cover_html(slug, src):
    c = COVERS[slug]
    a = c['accent']
    story = ''.join('<p>%s</p>' % s for s in c['story'])
    inside = ''.join('<div class="cv-it"><span style="background:%s">%d</span><b>%s</b> %s</div>' % (a, i, q, t)
                     for i, (q, t) in enumerate(c['inside'], 1))
    return (START + '\n<div class="page cv" id="cover">'
            '<div class="top-strip"><table><tr><td>%s</td><td>renalcarematters.com · 2026</td></tr></table></div>'
            '<div class="cv-head"><div class="cv-tag" style="background:%s">%s</div>'
            '<div class="cv-title">%s</div><div class="cv-sub">%s</div></div>'
            '<div class="cv-imgwrap"><img class="cv-img" src="%s" alt="%s"><div class="cv-credit">© renalcarematters.com</div></div>'
            '<div class="cv-cap">“%s”</div><div class="cv-rule"></div>'
            '<table class="cv-two"><tr><td class="cv-story"><div class="cv-inl">The story behind the picture</div>%s'
            '<div class="cv-note">A composite story based on common cases; names are invented.</div></td>'
            '<td class="cv-inside"><div class="cv-inl">Inside this guide</div>%s'
            '<div class="cv-sale"><b>%s</b> %s</div></td></tr></table>'
            '<div class="cv-ftr">For educational use only. This handout does not replace advice from your own doctor or care team. <span>renalcarematters.com</span></div>'
            '</div>\n' % (c['strip'], a, c['tag'], c['title'].replace('<em>', '<em style="color:%s">' % a), c['sub'],
                          src, H.escape(c['alt']), c['caption'], story, inside, c['warn'][0], c['warn'][1])
            + END + '\n')


def inject(html, slug, src):
    html = re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', '', html, flags=re.S)
    m = re.search(r'<body[^>]*>\n?', html)
    return html[:m.end()] + cover_html(slug, src) + html[m.end():]


def render(src_html, pdf):
    from weasyprint import HTML
    HTML(str(src_html)).write_pdf(str(pdf))


def main(argv):
    if '--preview' in argv:
        out = Path(argv[argv.index('--preview') + 1])
        slugs = [a for a in argv if not a.startswith('-') and a in COVERS] or list(COVERS)
        for s in slugs:
            img = IMG / ('cover-%s.jpg' % s)
            tmp = DL / ('_preview-cover-%s.html' % s)
            tmp.write_text(inject((DL / (s + '.html')).read_text(encoding='utf-8'), s, '../images/handouts/covers/' + img.name), encoding='utf-8')
            render(tmp, out / ('preview-%s-with-cover.pdf' % s))
            tmp.unlink()
            print('preview', s)
    elif '--apply' in argv:
        slugs = [a for a in argv if not a.startswith('-') and a in COVERS] or list(COVERS)
        for s in slugs:
            p = DL / (s + '.html')
            p.write_text(inject(p.read_text(encoding='utf-8'), s, '../images/handouts/covers/cover-%s.jpg' % s), encoding='utf-8')
            subprocess.run([sys.executable, str(ROOT / 'build_companion_pdfs.py'), s], check=True, cwd=ROOT, stdout=subprocess.DEVNULL)
            print('applied', s)
    else:
        print(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
