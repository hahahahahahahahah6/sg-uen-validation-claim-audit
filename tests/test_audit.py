import doctest
import importlib
import json
from pathlib import Path
import pkgutil
import subprocess
import sys
import tempfile
import unittest

from sg_uen_validation_claim_audit.audit import audit, claims, evidence, prose
from sg_uen_validation_claim_audit.phrases import UENVALIDATION, NOUENVALIDATION, GENERIC_NAMES, README_PROSE_BAN

ROOT = Path(__file__).resolve().parents[1]
PROBES = ('00192200M', '00192200X', '99999999X', '00000000X', '0019220AM', '0019220', '197401143C', '00192200M00')
try:
    from stdnum.sg import uen
except ImportError:
    uen = None

PHRASE_HAZARDS = [
    ('validate uen', 'In tool docs it almost always names judging whether a string passes a UEN shape, but it can also name checking a business record in a registry, not a number judgement, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen validation', 'In tool docs it almost always names judging whether a string passes a UEN shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen validator', 'It almost always names software which judges whether strings pass a UEN shape, but it can also name a hosted web page that checks a pasted value, not the tool\'s own code, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen check', 'It almost always names judging whether a string passes a UEN shape, but it can also name a check on a company record, not a number judgement, so a doc that means that is a false positive the tool flags for a human.'),
    ('check uen', 'It almost always names judging whether a string passes a UEN shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.'),
    ('verify uen', 'It almost always names judging whether a string passes a UEN shape, but it can also name confirming that a displayed number belongs to the right business, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen verification', 'It almost always names judging whether a string passes a UEN shape, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool\'s own code, so a doc that means that is a false positive the tool flags for a human.'),
    ('validate uen format', 'It almost always names judging whether a string passes a UEN shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen format validation', 'It almost always names judging whether a string passes a UEN shape, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.'),
    ('valid uen', 'It almost always names a string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen is valid', 'It almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen is invalid', 'It almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen validity', 'It almost always names whether a string passes a UEN shape, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen checker', 'It almost always names software which judges whether strings pass a UEN shape, but it can also name a hosted web page that checks a pasted value, not the tool\'s own code, so a doc that means that is a false positive the tool flags for a human.'),
    ('validate uen number', 'It almost always names judging whether a string passes a UEN shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen number validation', 'It almost always names judging whether a string passes a UEN shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen number validator', 'It almost always names software which judges whether strings pass a UEN shape, but it can also name a hosted web page that checks a pasted value, not the tool\'s own code, so a doc that means that is a false positive the tool flags for a human.'),
    ('validate sg uen', 'It almost always names judging whether a string passes a Singapore number shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.'),
    ('sg uen validation', 'It almost always names judging whether a string passes a Singapore number shape, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.'),
    ('uen code validation', 'It almost always names judging whether a string passes a UEN shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.'),
]
TERM_HAZARDS = [
    'The bare term "uen" alone is NOT a UENVALIDATION wording: it names the number itself and a Singapore business register entry, not a judgement about it, so a doc that only ever says "uen" with no validation verb is not a claim this tool flags.',
    'The bare term "UEN" alone is NOT a UENVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "UEN" with no validation verb is not a claim this tool flags.',
    'The bare term "unique entity number" alone is NOT a UENVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "unique entity number" with no validation verb is not a claim this tool flags.',
    'The bare term "UEN number" alone is NOT a UENVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "UEN number" with no validation verb is not a claim this tool flags.',
    'The bare term "entity number" alone is NOT a UENVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "entity number" with no validation verb is not a claim this tool flags.',
    'The bare term "check letter" alone is NOT a UENVALIDATION wording: it names the letter itself, not a judgement about it, so a doc that only ever says "check letter" with no validation verb is not a claim this tool flags.',
    'The bare term "ACRA" alone is NOT a UENVALIDATION wording: it names the business authority, not a judgement about a number, so a doc that only ever says "ACRA" with no validation verb is not a claim this tool flags.',
    'The bare term "mod 11" alone is NOT a UENVALIDATION wording: it names a check-letter arithmetic, not a judgement about a UEN, so a doc that only ever says "mod 11" with no UEN verb is not a claim this tool flags.',
    'The bare term "business number" alone is NOT a UENVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "business number" with no validation verb is not a claim this tool flags.',
]
HAND_ROLLED = (
    "import re\n"
    "PATTERN = re.compile(r'^[0-9]{8}[A-Z]$|^[0-9]{9}[A-Z]$')\n"
    "BUSINESS_WEIGHTS = (10, 4, 9, 3, 8, 2, 7, 1)\n"
    "LOCAL_WEIGHTS = (10, 8, 6, 4, 9, 7, 5, 3, 1)\n"
    "OTHER_WEIGHTS = (4, 3, 5, 3, 10, 2, 2, 5, 7)\n"
    "BUSINESS_LOOKUP = 'XMKECAWLJDB'\n"
    "LOCAL_LOOKUP = 'ZKCMDNERGWH'\n"
    "ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWX0123456789'\n"
    "FIRST_LETTERS = ('R', 'S', 'T')\n"
    "def check(number):\n"
    "    total = sum(int(n) * w for n, w in zip(number, BUSINESS_WEIGHTS))\n"
    "    return BUSINESS_LOOKUP[total % 11]\n"
)

class AuditTests(unittest.TestCase):
    def test_lists(self):
        for values, count in ((UENVALIDATION, 50), (NOUENVALIDATION, 24), (GENERIC_NAMES, 24)):
            self.assertEqual(len(values), count)
            self.assertEqual(len(set(values)), count)
        self.assertFalse(set(UENVALIDATION) & set(NOUENVALIDATION))
        self.assertFalse(set(UENVALIDATION) & set(GENERIC_NAMES))
        self.assertFalse(set(NOUENVALIDATION) & set(GENERIC_NAMES))
        for item in NOUENVALIDATION:
            with self.subTest(item=item): self.assertTrue(any(yes in item for yes in UENVALIDATION))
        for item in GENERIC_NAMES:
            with self.subTest(item=item): self.assertIn(item.replace('_', ' '), UENVALIDATION)
        self.assertEqual(set(README_PROSE_BAN), set(UENVALIDATION + NOUENVALIDATION))
        for actual, expected in (
            (UENVALIDATION, ('validate uen', 'validates uen', 'validating uen', 'uen validation', 'uen validator', 'uen validation check', 'check uen', 'checks uen', 'checking uen', 'uen check', 'uen checker', 'verify uen', 'verifies uen', 'verifying uen', 'uen verification', 'uen is valid', 'uen is invalid', 'valid uen', 'invalid uen', 'uen validity', 'uen format validation', 'validate uen format', 'is valid uen', 'is uen valid', 'uen format check', 'check uen format', 'validate uen value', 'uen value validation', 'validate uen number', 'validates uen number', 'validating uen number', 'uen number validation', 'uen number validator', 'check uen number', 'uen number check', 'verify uen number', 'uen number verification', 'valid uen number', 'uen number is valid', 'uen number validity', 'validate sg uen', 'sg uen validation', 'validate unique entity number', 'unique entity number validation', 'validate acra uen', 'acra uen validation', 'validate entity number', 'entity number validation', 'validate uen code', 'uen code validation')),
            (NOUENVALIDATION, ('no uen validation', 'does not validate uen', 'no uen validator', 'no uen validation check', 'does not support uen validation', 'without uen validation', 'uen validation not supported', 'uen validation not available', 'cannot validate uen', 'cannot check uen', 'does not check uen', 'no uen check', 'does not verify uen', 'no uen verification', 'uen validation not implemented', 'does not validate uen format', 'does not check uen format', 'no uen format validation', 'does not validate uen value', 'no uen number validation', 'does not validate uen number', 'no sg uen validation', 'does not validate sg uen', 'does not validate uen code')),
            (GENERIC_NAMES, ('validate_uen', 'validates_uen', 'validating_uen', 'uen_validation', 'uen_validator', 'uen_validation_check', 'check_uen', 'uen_check', 'uen_checker', 'verify_uen', 'uen_verification', 'is_valid_uen', 'uen_is_valid', 'uen_validity', 'validate_uen_format', 'uen_format_validation', 'validate_uen_number', 'uen_number_validation', 'check_uen_number', 'uen_number_check', 'validate_sg_uen', 'sg_uen_validation', 'validate_unique_entity_number', 'unique_entity_number_validation')),
        ):
            self.assertEqual(actual, expected)

    def test_claims(self):
        for item in UENVALIDATION:
            with self.subTest(item=item): self.assertEqual(claims(item), (True, False))
        for item in NOUENVALIDATION:
            with self.subTest(item=item): self.assertEqual(claims(item), (False, True))
        for item in ('validates uens', 'constituency', 'unique entity number'):
            with self.subTest(item=item): self.assertEqual(claims(item), (False, False))
        self.assertEqual(claims(prose('```\nvalidate uen\n```')), (False, False))
        self.assertEqual(claims(prose('~~~\nvalidate uen\n~~~')), (False, False))
        self.assertEqual(claims(prose('`validate uen`')), (True, False))

    def test_stdnum(self):
        if uen is None: self.skipTest('python-stdnum not installed')
        from stdnum.exceptions import InvalidLength, InvalidFormat, InvalidChecksum, InvalidComponent
        self.assertTrue(issubclass(InvalidLength, InvalidFormat))
        good = ['00192200M', '99999999X', '00000000X', '197401143C', 'S16FC0121D', 'T01FC6132D', '00192200m', 's16fc0121d', ' 00192200M ', '00192200M\t', '00192200M\n', '00192200M\r\n', '00192200M\u00a0', '００１９２２００M', ['00192200M'], ['0019', '2200M'], ('00192200M',), {'00192200M'}]
        for value in good:
            with self.subTest(value=value):
                self.assertTrue(uen.is_valid(value))
                self.assertEqual(uen.validate(value), 'S16FC0121D' if value == 's16fc0121d' else ('00192200M' if value not in ('99999999X', '00000000X', '197401143C', 'S16FC0121D', 'T01FC6132D') else value))
        groups = [(InvalidChecksum, ['00192200X', '197401143X', 'S16FC0121X', 'T01FC6132X', 'T26FC0121D', 'S99FC0121D', 'R16FC0121D']), (InvalidComponent, ['297401143C', '999901143C', '202701143C', 'T99FC0121D', 'T27FC0121D', 'S16ZZ0121D', 'X16FC0121D']), (InvalidFormat, ['0019220AM', '001922001', 'S1AFC0121D', 'S16FC01A2D', '0019 2200M', '0019-2200M', '0019.2200M', '0019:2200M', '0019_2200M', '00192200M.', '00192200M\u200b', '0019\t2200M', '0019\n2200M', '00192200M\u2014', '00192200M\u2013', 192200, b'00192200M', None, '٠٠١٩٢٢٠٠M']), (InvalidLength, ['', '123456', '1234567890A', '0019220', '00192200M00', ['00192200M', '00192200M'], {'x': '00192200M'}, []])]
        for exc, values in groups:
            for value in values:
                with self.subTest(value=value):
                    self.assertFalse(uen.is_valid(value))
                    with self.assertRaises(exc) as caught: uen.validate(value)
                    self.assertIs(type(caught.exception), exc)
        for name, pairs in {'compact': [('0019 2200M','0019 2200M'), (' 00192200M ','00192200M'), ('00192200M\t','00192200M'), ('0019-2200M','0019-2200M'), ('0019.2200M','0019.2200M'), ('0019:2200M','0019:2200M'), ('0019_2200M','0019_2200M'), ('00192200M\u2014','00192200M-'), ('00192200M\u2013','00192200M-'), ('00192200M\u00a0','00192200M'), ('00192200M\u200b','00192200M\u200b'), ('0019\t2200M','0019\t2200M'), ('00192200m','00192200M'), ('s16fc0121d','S16FC0121D'), ('００１９２２００M','00192200M'), (['00192200M'],'00192200M'), ({'x':'00192200M'},'X'), ([], '')], 'clean': [(' 00192200M ', ' 00192200M '), ('0019-2200M','0019-2200M')], 'format': [('00192200M','00192200M'), ('0019 2200M','0019 2200M'), ('','')], 'calc_business_check_digit': [('00192200','M'), ('99999999','X'), ('00000000','X'), ('12345678','M'), ('55555555','X'), ('','X'), ('1234567890','M'), ('1234567','C'), ('12345678A','M'), (['00192200'],'M')], 'calc_local_company_check_digit': [('197401143','C'), ('999999999','D'), ('000000000','Z'), ('123456789','E'), ('555555555','K'), ('','Z'), ('1234567890','E'), ('1234567','E'), (['00192200'],'G')], 'calc_other_check_digit': [('S16FC0121','D'), ('T01FC6132','D'), ('12345678','F'), ('123456789','C'), ('S16FC012','H'), ('','G'), ('12345678A','F'), (['00192200'],'H')]}.items():
            for value, expected in pairs:
                with self.subTest(function=name, value=value): self.assertEqual(getattr(uen, name)(value), expected)
        for name in ('calc_business_check_digit', 'calc_local_company_check_digit', 'calc_other_check_digit'):
            for value in (None, 12345678, b'00192200'):
                with self.subTest(name=name, value=value):
                    with self.assertRaises(InvalidFormat): getattr(uen, name)(value)
        for name, value in [('calc_local_company_check_digit','12345678A'), ('calc_other_check_digit','S99ZZ9999')]:
            with self.assertRaises(ValueError): getattr(uen,name)(value)
        for name in ('validate','is_valid','compact','clean','isdigits','format','calc_business_check_digit','calc_local_company_check_digit','calc_other_check_digit'):
            self.assertTrue(hasattr(uen,name), name)
        for name in ('calc_check_digit','calc_check_digits','checksum','info','get_bank','get_branch','get_account','get_account_number','mask','split','get_iban','to_iban','check_kps'):
            self.assertFalse(hasattr(uen,name), name)
        self.assertEqual(doctest.testmod(uen), (1, 5))
        self.assertEqual(doctest.testmod(uen, optionflags=doctest.IGNORE_EXCEPTION_DETAIL), (0, 5))
        # Enumerate every stdnum module and compare the complete acceptor sets.
        import stdnum
        rows = [
            'gs1_128 sg.uen',
            'gs1_128',
            'gs1_128 iso7064.mod_37_36 sg.uen',
            'gs1_128 sg.uen',
            'gs1_128',
            'ar.dni gs1_128 iso7064.mod_11_2 li.peid sm.coe verhoeff',
            'sg.uen',
            'gs1_128',
        ]
        found = [set() for _ in PROBES]
        walked = leaf = 0
        for entry in pkgutil.walk_packages(stdnum.__path__, 'stdnum.'):
            walked += 1
            if entry.ispkg: continue
            leaf += 1
            mod = importlib.import_module(entry.name)
            if not hasattr(mod, 'is_valid'): continue
            for i, value in enumerate(PROBES):
                try:
                    if mod.is_valid(value): found[i].add(entry.name[7:])
                except Exception:
                    pass
        self.assertEqual(walked, 337)
        self.assertEqual(leaf, 247)
        for i, row in enumerate(rows):
            with self.subTest(probe=PROBES[i]): self.assertEqual(found[i], set(row.split()))

    def test_evidence_forms(self):
        positives = ['from stdnum.sg.uen import validate\nvalidate(x)', 'from stdnum.sg.uen import is_valid as v\nv(x)', 'import stdnum.sg.uen\nstdnum.sg.uen.validate(x)', 'import stdnum.sg.uen as x\nx.validate(y)', 'from stdnum.sg import uen\nuen.is_valid(x)', 'import stdnum.sg\nstdnum.sg.uen.validate(x)', 'import stdnum\nstdnum.sg.uen.validate(x)']
        positives += ['from other import '+n+'\n'+n+'(x)' for n in GENERIC_NAMES]
        positives += ['obj.'+n+'(x)' for n in GENERIC_NAMES]
        for source in positives:
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('validate(x)', 'other.validate(x)', 'from stdnum.sg.uen import validate\ndef validate(x): pass\nvalidate(x)', 'from stdnum.sg import uen\nuen = object()\nuen.validate(x)', 'import uen\nuen.validate(x)', 'from stdnum.sg.uen import validate\nwith thing() as validate: pass\nvalidate(x)', 'import stdnum.sg.uen\nuen.validate(x)', 'from stdnum import sg\nsg.uen.validate(x)', 'import stdnum.sg.uen as u\nu = x\nu.validate(x)', '"stdnum.sg.uen.validate(x)"', '# stdnum.sg.uen.validate(x)\nx = 1', 'import re\nre.match(r"[0-9]{9,10}", x)', "import subprocess\nsubprocess.run(['python3', '-m', 'stdnum.sg.uen'])", 'invalid syntax !'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        for name in ('is_handle', 'is_rfc3987_iri', 'is_email', 'is_url', 'is_urn', 'is_lsid'):
            with self.subTest(name=name): self.assertFalse(evidence('import idutils\nidutils.' + name + '(x)'))
        self.assertTrue(evidence(HAND_ROLLED))
        variants = {
            'no shape': HAND_ROLLED.replace('[0-9]{8}', '[0-9]+').replace('[0-9]{9}', '[0-9]+'),
            'no weights': HAND_ROLLED.replace("OTHER_WEIGHTS = (4, 3, 5, 3, 10, 2, 2, 5, 7)\n", ''),
            'no lookup': HAND_ROLLED.replace("ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWX0123456789'\n", ''),
            'no component': HAND_ROLLED.replace("FIRST_LETTERS = ('R', 'S', 'T')\n", ''),
            'no mod': HAND_ROLLED.replace('total % 11', 'total'),
        }
        for label, source in variants.items():
            with self.subTest(label=label): self.assertFalse(evidence(source))

    def test_not_evidence(self):
        for name in ('compact','clean','isdigits','format','calc_business_check_digit','calc_local_company_check_digit','calc_other_check_digit'):
            with self.subTest(name=name): self.assertFalse(evidence('from stdnum.sg import uen\nuen.'+name+'(x)'))
        modules = ('luhn','verhoeff','damm','gs1_128','iso7064.mod_37_36','iso7064.mod_11_2','iso7064.mod_11_10','ar.dni','li.peid','sm.coe','de.stnr','kr.brn','gb.nhs','gb.vat','gb.utr','ch.esr','pt.cc','ar.cbu','ar.cuit','ar.personalid','ar.vat','us.ssn','fr.nir','fr.siren','fr.siret','be.nn','es.ccc','es.iban','iban','ca.sin','fi.hetu','de.idnr','hr.oib','dk.cvr','ua.edrpou','imei','meid','in_.aadhaar','isin','pl.pesel','es.dni','isni','cn.ric')
        for name in modules:
            with self.subTest(module=name): self.assertFalse(evidence('import stdnum.'+name+'\nstdnum.'+name+'.is_valid(x)'))
        for module, names in [('validators','visa mastercard amex isin iban card_number card email url'),('idutils','is_pmid is_viaf is_gnd is_isbn10 is_isbn13 is_issn is_orcid is_doi normalize_pid to_url')]:
            for name in names.split():
                with self.subTest(name=name): self.assertFalse(evidence('import '+module+'\n'+module+'.'+name+'(x)'))
        for source in ('import validators\nvalidators.card_number(x)', 'import idutils\nidutils.is_pmid(x)', 'import re\nre.match(x,y)', '"validate_uen(x)"', 'import subprocess\nsubprocess.run(x)', 'def broken(:'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        if uen is None: self.skipTest('python-stdnum not installed')
        from stdnum.exceptions import InvalidComponent
        from stdnum.util import isdigits
        self.assertFalse(isdigits('００１９２２００M'))
        expected = {'gs1_128': set(PROBES) - {PROBES[6]}, 'sg.uen': {PROBES[i] for i in (0,2,3,6)}, 'iso7064.mod_37_36': {PROBES[2]}, 'iso7064.mod_11_2': {PROBES[5]}, 'ar.dni': {PROBES[5]}, 'li.peid': {PROBES[5]}, 'sm.coe': {PROBES[5]}, 'verhoeff': {PROBES[5]}}
        for name in modules + ('sg.uen',):
            try:
                module = importlib.import_module('stdnum.'+name)
            except ModuleNotFoundError:
                self.assertIn(name, ('ar.personalid', 'ar.vat'))
                continue
            for value in PROBES:
                with self.subTest(module=name, value=value): self.assertEqual(bool(module.is_valid(value)), value in expected.get(name,set()))
        def accepts(modname, probe):
            mod = importlib.import_module('stdnum.' + modname)
            return bool(mod.is_valid(probe))
        from stdnum import luhn, damm, verhoeff
        for mod, indices in [(luhn, set()), (damm, set()), (verhoeff, {5})]:
            for i, value in enumerate(PROBES):
                with self.subTest(module=mod.__name__, value=value): self.assertEqual(mod.is_valid(value), i in indices)
        for modname, indices in [('de.stnr', set()), ('kr.brn', set()), ('gb.nhs', set()), ('gb.vat', set()), ('gb.utr', set()), ('ch.esr', set()), ('pt.cc', set()), ('ar.cbu', set()), ('ar.cuit', set()), ('us.ssn', set()), ('fr.nir', set()), ('fr.siren', set()), ('fr.siret', set()), ('be.nn', set()), ('es.ccc', set()), ('es.iban', set()), ('iban', set()), ('ca.sin', set()), ('fi.hetu', set()), ('de.idnr', set()), ('hr.oib', set()), ('dk.cvr', set()), ('ua.edrpou', set()), ('imei', set()), ('meid', set()), ('in_.aadhaar', set())]:
            for i, value in enumerate(PROBES):
                with self.subTest(module=modname, value=value): self.assertEqual(accepts(modname, value), i in indices)
        from stdnum.iso7064 import mod_11_10
        for value in PROBES:
            with self.subTest(value=value): self.assertFalse(mod_11_10.is_valid(value))
        for modname in ('ar.personalid', 'ar.vat'):
            with self.subTest(module=modname):
                with self.assertRaises(ModuleNotFoundError): importlib.import_module('stdnum.' + modname)
        from stdnum import iban
        with self.assertRaises(InvalidComponent): iban.validate('SG89UOBA12345678901234')
        self.assertTrue(iban.is_valid('GB82WEST12345698765432'))
        self.assertFalse(importlib.import_module('stdnum.es.iban').is_valid('GB82WEST12345698765432'))
        self.assertFalse(uen.is_valid('2850590940090418135201'))
        try: import validators
        except ImportError: validators = None
        if validators:
            from validators import ValidationError
            for name in ('uen','is_uen','sg_uen','is_sg_uen','sg','is_sg','unique_entity_number','is_unique_entity_number','uen_number','is_uen_number'): self.assertFalse(hasattr(validators,name))
            for name in ('card_number','iban','isin','visa','mastercard','amex','email','url'):
                for value in PROBES:
                    with self.subTest(name=name,value=value): self.assertIsInstance(getattr(validators,name)(value), ValidationError)
            for value in PROBES:
                with self.subTest(value=value): self.assertIs(type(validators.isin(value)), ValidationError)
            for name in ('card_number', 'iban', 'isin'):
                for value in PROBES:
                    with self.subTest(name=name, value=value): self.assertIs(type(getattr(validators, name)(value)), ValidationError)
            with self.assertRaises(TypeError): validators.card(PROBES[0])
        try: import idutils
        except ImportError: idutils = None
        if idutils:
            self.assertNotIn('uen', idutils.IDUTILS_PID_SCHEMES)
            for value in PROBES:
                with self.subTest(value=value):
                    self.assertEqual(bool(idutils.is_pmid(value)), value == PROBES[5])
                    self.assertEqual(bool(idutils.is_gnd(value)), value == PROBES[6])
                    self.assertFalse(idutils.is_viaf(value))
                    self.assertEqual(idutils.detect_identifier_schemes(value), ['pmid'] if value == PROBES[5] else ['gnd'] if value == PROBES[6] else [])
                    for name in ('is_isbn10','is_isbn13','is_issn','is_orcid'): self.assertIs(getattr(idutils,name)(value), False)
                    self.assertIsNone(idutils.is_doi(value))
                    self.assertEqual(idutils.normalize_pid(value,'uen'), value)
                    self.assertEqual(idutils.to_url(value,'uen'), '')

    def test_cli(self):
        def run(*args): return subprocess.run([sys.executable, '-m', 'sg_uen_validation_claim_audit', *args], cwd=str(ROOT), text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit','/not/a/real/path').returncode, 1)
        self.assertEqual(run('audit',str(ROOT)).returncode, 0)
        for text, expected in [('documented uen validation claim false',(True,False)), ('uen validation claim audit',(True,False)), ('documented no uen validation claim false',(False,True))]:
            with self.subTest(text=text):
                with tempfile.TemporaryDirectory() as d:
                    p=Path(d); (p/'README.md').write_text(text)
                    if expected[1]: (p/'source.py').write_text('from stdnum.sg.uen import validate\nvalidate(x)')
                    result=run('audit',d,'--json'); data=json.loads(result.stdout)
                    self.assertEqual(result.returncode,2)
                    self.assertEqual(data['findings'][0]['id'], 'documented-no-uen-validation-claim-false' if expected[1] else 'documented-uen-validation-claim-false')
                    self.assertEqual(claims(text),expected)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'docs').mkdir(); (p/'docs/a.md').write_text('validate uen')
            self.assertEqual(run('audit',d).returncode,2)
            self.assertEqual(run('audit',d,'--ignore','docs','--ignore','other').returncode,0)
            (p/'tests').mkdir(); (p/'tests/test_x.py').write_text('from stdnum.sg.uen import validate\nvalidate(x)')
            self.assertEqual(run('audit',d).returncode,0)
            self.assertEqual(run('audit',d,'--fail-on','medium').returncode,2)
        readme=(ROOT/'README.md').read_text()
        readme_prose = prose(readme)
        self.assertEqual(claims(readme_prose), (False,False))
        self.assertEqual(audit(str(ROOT))['findings'], [])
        self.assertEqual(json.loads(run('audit', str(ROOT), '--json').stdout)['findings'], [])
        for ident in ('documented-uen-validation-claim-false', 'documented-no-uen-validation-claim-false', 'sg_uen_validation_claim_audit', 'sg-uen-validation-claim-audit'):
            with self.subTest(ident=ident): self.assertNotIn(ident, readme_prose)
        self.assertNotIn('the phrase',readme.lower()); self.assertNotIn('a tool that',readme.lower())
        self.assertEqual(len(PHRASE_HAZARDS), 20)
        self.assertEqual(len(TERM_HAZARDS), 9)
        for wording, sentence in PHRASE_HAZARDS:
            with self.subTest(wording=wording):
                block = '```\n' + wording + '\n```'
                self.assertEqual(readme.count(block), 1)
                after = readme[readme.index(block) + len(block):].lstrip()
                self.assertTrue(after.startswith(sentence))
                self.assertIn(sentence, readme_prose)
        for sentence in TERM_HAZARDS:
            with self.subTest(sentence=sentence[:40]): self.assertIn(sentence, readme_prose)
        ext=Path('/home/hatch/workspace/autonomous-2026-10-24/.r360-extract/required-sentences.txt')
        if ext.exists():
            required = ext.read_text().splitlines()
            self.assertEqual(len(required), 54)
            for sentence in required:
                with self.subTest(sentence=sentence[:40]): self.assertIn(sentence, readme_prose)
        nb_path=Path('/home/hatch/workspace/autonomous-2026-10-24/.r360-extract/neighbours.txt')
        if nb_path.exists():
            neighbours = nb_path.read_text().splitlines()
            self.assertEqual(len(neighbours), 204)
            start = 0
            for line in neighbours:
                with self.subTest(line=line[:40]):
                    found = readme_prose.find(line, start)
                    self.assertGreaterEqual(found, 0)
                    start = found + len(line)

if __name__ == '__main__': unittest.main()
