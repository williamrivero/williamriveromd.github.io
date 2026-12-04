"""Regression checks for the Reading the Numbers editorial audit."""
import re
import unittest
from pathlib import Path
from stats_data import STATS
from glossary_data import BASIC
import apply_study_tools as tools
from build_numbers import build_page, js_pattern


def entry(label):
    for t in STATS:
        if label == t['label'] or label in t.get('aliases', []):
            return t
    return next(dict(t, meaning=t['definition']) for t in BASIC if label == t['label'])


class NumbersAudit(unittest.TestCase):
    def test_wrong_sense_exclusions(self):
        examples = {
            'Uncontrolled study': ['uncontrolled hypertension', 'uncontrolled psychiatric illness'],
            'Adjusted estimate': ['adjusted at 1 and 3 hours', 'kidney failure-adjusted walking speed',
                                  'not adjusted for multiple comparisons'],
            'Crude estimate': ['crude proxies'],
            'On-treatment analysis': ['total slope on treatment'],
            'Stratification': ['risk-stratification table', 'stratify risk'],
            'Inconsistency': ['source inconsistency', 'inconsistently reported'],
        }
        for label, texts in examples.items():
            for text in texts:
                with self.subTest(label=label, text=text):
                    self.assertIsNone(re.search(entry(label)['pattern'], text, re.I))

    def test_analysis_senses(self):
        examples = {'Uncontrolled study': 'uncontrolled intervention study',
                    'Adjusted estimate': 'adjusted hazard ratio', 'Crude estimate': 'crude risk',
                    'On-treatment analysis': 'on-treatment analysis', 'Stratification': 'stratified by center',
                    'Inconsistency': 'GRADE domains (risk of bias, imprecision, inconsistency, indirectness)'}
        for label, text in examples.items():
            with self.subTest(label=label):
                self.assertIsNotNone(re.search(entry(label)['pattern'], text, re.I))

    def test_requested_definitions(self):
        exact = {
            ('Early stopping', 'watch'): 'Trials stopped early for benefit tend to overestimate the effect, especially when few events have accrued; not every early stop signals benefit.',
            ('Per-protocol analysis', 'meaning'): 'An analysis restricted to participants, or follow-up time, that adhered to the protocol, aiming to estimate the effect of receiving treatment as specified.',
            ('Inverse probability of treatment weighting (IPTW)', 'meaning'): 'Weighting each person by the inverse of the estimated probability of receiving the treatment they actually received, to balance measured characteristics.',
            ('Quartile', 'meaning'): 'One of three cut points that divide ordered observations into four equal-sized groups; also used loosely for the groups themselves.',
            ('I-squared (I²)', 'watch'): 'I² is a relative measure that rises with study precision; it does not show how much effects actually vary. Check τ² or the prediction interval.',
            ('Noninferiority margin', 'meaning'): 'The prespecified largest difference by which the new treatment may be worse than the comparator and still be considered noninferior.',
            ('Rule of three', 'meaning'): 'With zero events among n participants, about 3/n approximates the upper limit of the 95% confidence interval for the event risk.',
        }
        for (label, field), value in exact.items():
            with self.subTest(label=label):
                if label == 'Inverse probability of treatment weighting (IPTW)':
                    self.assertIn('For IPTW: ' + value, entry(label)[field])
                else:
                    self.assertEqual(entry(label)[field], value)
        self.assertIn("Note when a 'modified' ITT population excludes some randomized participants.", entry('Intention-to-treat (ITT)')['read'])
        self.assertIn('When competing events are treated as censoring, it overstates the cumulative incidence of the event of interest.', entry('Kaplan–Meier estimate')['watch'])
        self.assertIn("and whether the comparator's effect is assumed to be preserved.", entry('Noninferiority margin')['read'])
        self.assertIn('master protocol', entry('Adaptive platform trial')['meaning'])
        self.assertIn('prespecified rules', entry('Adaptive platform trial')['meaning'])

    def test_missing_terms(self):
        for label, filename in [('Multiple imputation', 'majesty-obinutuzumab-membranous.html'),
                                ('Intercurrent events', 'align-applause-origin-visionary-igan.html'),
                                ('Modified intention-to-treat', 'icraki-intermittent-vs-continuous-rrt.html')]:
            self.assertRegex((tools.JC / filename).read_text(), entry(label)['pattern'])

    def test_no_duplicate_glossary(self):
        glossary = tools.glossary_html('Intention-to-treat (ITT), sham-controlled trial and per-protocol analysis.')
        self.assertNotIn('<dt>Intention-to-treat', glossary)
        self.assertNotIn('<dt>Sham', glossary)

    def test_single_definition_home(self):
        from bs4 import BeautifulSoup
        from build_numbers import numbers_html
        text = 'mean 10; median; IQR; quartile; variance; denominator; CI HR NNT OR RR AUC GRADE RCT PICO PROSPERO ROBINS-I RoB 2 STROBE'
        gloss = BeautifulSoup(tools.glossary_html(text), 'html.parser')
        nums = BeautifulSoup(numbers_html(text), 'html.parser')
        labels = [d.get_text() for d in gloss.select('dt')]
        for t in BASIC:
            self.assertEqual(labels.count(t['label']), 1)
            self.assertNotIn(t['label'], [d.get_text() for d in nums.select('dt')])
        for abbr in ('CI', 'HR', 'NNT', 'OR', 'RR', 'AUC', 'GRADE', 'RCT', 'PICO', 'PROSPERO', 'ROBINS-I', 'RoB 2', 'STROBE'):
            self.assertNotIn(abbr, labels)
        self.assertIn('data-gl-pattern=', str(gloss))

    def test_search_records(self):
        for filename in ('index.html', 'reading-the-numbers.html', 'pisces-fish-oil-hemodialysis.html'):
            url, doc = tools.record(tools.JC / filename)
            self.assertEqual(url, '/' if filename == 'index.html' else '/' + Path(filename).stem)
            self.assertNotIn('/journal-club/', url)
            self.assertIn('About the Journal Club' if filename == 'index.html' else
                          ('Journal Club reference' if filename == 'reading-the-numbers.html' else 'Appraisal'), doc)

    def test_canonical_terms_before_arrows(self):
        pairs = [('Multiple testing', 'Multiplicity'), ('Fixed-sequence testing', 'Hierarchical testing'),
                 ('Correlation coefficient (ρ)', 'Correlation'), ('C statistic', 'Area under the curve (AUC)'),
                 ('Protocol-adherent analysis', 'Per-protocol analysis'),
                 ('Pseudopopulation', 'Inverse probability of treatment weighting (IPTW)'),
                 ('Certainty of evidence', 'GRADE certainty'), ('Acute and chronic slope', 'eGFR slope'),
                 ('Regression intercept', 'Egger regression')]
        for canonical, alias in pairs:
            with self.subTest(canonical=canonical):
                self.assertEqual(entry(alias)['label'], canonical)
                self.assertIn(alias, entry(canonical)['aliases'])
                self.assertNotIn(alias, [t['label'] for t in STATS])
        for label in ('Mean', 'Median', 'Interquartile range (IQR)', 'Quartile', 'Variance', 'Denominator'):
            self.assertNotIn(label, [t['label'] for t in STATS])
            self.assertIn(label, [t['label'] for t in BASIC])

    def test_data_and_shell(self):
        labels = [t['label'] for t in STATS]
        self.assertEqual(len(set(labels)), len(labels))
        for t in STATS:
            re.compile(t['pattern'], re.I)
            self.assertNotIn('(?-i:', js_pattern(t))
            for field in ('meaning', 'why', 'read', 'watch'):
                self.assertTrue(t[field].strip())
        self.assertNotIn('Prepared for Dr.', build_page())


if __name__ == '__main__':
    unittest.main()
