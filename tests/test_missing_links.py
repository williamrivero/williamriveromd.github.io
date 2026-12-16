"""Regression cases for the missing-value links seen in 404 traffic."""
import json
from pathlib import Path
import re
import subprocess
import unittest
from tools.link_safety import strip_missing_links

ROOT = Path(__file__).resolve().parents[1]


class MissingLinkTests(unittest.TestCase):
    def test_generator_renders_labels_without_missing_links(self):
        for value in [None, '', 'null', 'undefined', 'None', ' null ',
                      '/academy/null', '/drugs/null', '/drugs/supplements/null',
                      '/guides/null', '/drugs/category/null', 'None.html#quiz']:
            with self.subTest(value=value):
                self.assertEqual(strip_missing_links(f'<a class="card" href="{value}"><b>Label</b></a>'), '<b>Label</b>')
        valid = '<a href="/drugs/insulin.html?brand=Example#products">Insulin</a>'
        self.assertEqual(strip_missing_links(valid), valid)

    def test_client_guards_reject_missing_values(self):
        for name in ['academy-search', 'academy-notes', 'academy-certificate',
                     'academy-study-record', 'academy-placement', 'academy-review',
                     'calc-ui', 'calc-index', 'dosis-v2', 'site-nav']:
            text = (ROOT / 'assets' / (name + '.js')).read_text()
            guard = re.search(r'function validLink\(value\) \{.*?\n  \}', text, re.S)[0]
            program = guard + '''
const assert = require('assert');
for (const value of [null, undefined, '', 'null', 'None', 'undefined', '/academy/null', '/drugs/null', '/drugs/supplements/null', '/guides/null', '/drugs/category/null']) assert.equal(validLink(value), false);
for (const value of ['/drugs/insulin.html?brand=Example#products', 'module.html#quiz', '/guides/']) assert.equal(validLink(value), true);
'''
            subprocess.run(['node', '-e', program], check=True, capture_output=True)

    def test_data_fetch_does_not_request_null(self):
        import generate_drug_pages as drug
        core = drug.DRUG_JS.split('/* Drug Reference hero:')[0]
        program = core + """
const assert = require('assert'); const calls = [];
global.fetch = async u => { calls.push(u); return {ok:true,json:async()=>({})}; };
(async()=>{
 for (const u of [null,undefined,'','null','/drugs/null','/drugs/category/None']) {
   await assert.rejects(ddFetch(u));
 }
 assert.equal(calls.length,0);
 await ddFetch('/drugs/search-index.json');
 assert.deepEqual(calls,['/drugs/data-v.json','/drugs/search-index.json']);
})().catch(e=>{console.error(e);process.exit(1);});
"""
        subprocess.run(['node','-e',program],check=True,capture_output=True)

    def test_supplement_retired_brand_forwarding(self):
        import generate_supplement_pages as supp
        # The actual viewer script must forward old family slugs to either a
        # static page or the shared viewer, and reject missing brand parameters.
        for static, expected in [('new-brand', 'new-brand.html'), ('', 'view.html?b=new-brand')]:
            fixture = '''
const assert = require('assert'); let destination = null;
global.location = {search: '?b=old-brand', replace: u => destination=u};
const attrs = {'data-retired': '{"old-brand":"new-brand"}', 'data-static': STATIC};
global.document = {getElementById: id => id==='ds-view' ? {getAttribute: key => attrs[key] || ''} : id==='dsv-lead' ? {} : null};
global.fetch = () => {throw Error('Retired brands must forward before fetching');};
'''.replace('STATIC', json.dumps(static))
            subprocess.run(['node', '-e', fixture + supp.SUPP_JS + '\nassert.equal(destination,' + json.dumps(expected) + ');'], check=True, capture_output=True)


if __name__ == '__main__':
    unittest.main()
