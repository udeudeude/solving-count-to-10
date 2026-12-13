"""Independent standard-library skeptical audit of permanent H638 game flags.

Recalculates legal original whole-game winner and paired discordance records
from archived literal source-job outputs without importing H638's policy.
The policy and independent physical replay itself are verified by the
source-pinned three-job GitHub run 49121587908.
"""
import json
import unittest
from math import comb
from pathlib import Path

SOURCE = Path(__file__).with_name('H638_CAPTURED_VERIFIED_ORIGINAL_SIX.json')
ARMS = ('H196','H314_low','H348_conserve','H638_alternating')


def decode(text):
    if len(text)!=600 or any(text[i:i+2] not in ('00','01') for i in range(0,600,2)):
        raise AssertionError('not exactly 300 original 00/01 outcome bytes')
    return tuple(int(text[i:i+2],16) for i in range(0,600,2))


def matched(new,old):
    assert len(new)==len(old)
    return {'rescues':sum(a==1 and b==0 for a,b in zip(new,old)),
            'regressions':sum(a==0 and b==1 for a,b in zip(new,old)),
            'both_win':sum(a==b==1 for a,b in zip(new,old)),
            'both_lose':sum(a==b==0 for a,b in zip(new,old))}


def exact_p(rescues, regressions):
    m=rescues+regressions
    return min(1.0,2*sum(comb(m,k) for k in range(min(rescues,regressions)+1))/2**m) if m else 1.0


def audit():
    record=json.loads(SOURCE.read_text())
    assert record['source_commit']=='317df1ec95bbf645578138731302e2e8a04145bd'
    assert record['qualification_holdouts_used'] is False
    assert len(record['cohorts'])==2
    starts=(20644060000,20644160000)
    totals={k:0 for k in ARMS}
    summed={k:{name:0 for name in ('rescues','regressions','both_win','both_lose')}
            for k in ARMS if k!='H638_alternating'}
    for c,start in zip(record['cohorts'],starts):
        assert c['start']==start and c['n']==300 and c['physical_replay'] is True
        assert c['policy_conditioned_posterior'] is True
        result={k:decode(c['flags_hex'][k]) for k in ARMS}
        assert set(c['wins'])==set(ARMS)
        for k in ARMS:
            assert sum(result[k])==c['wins'][k]
            totals[k]+=sum(result[k])
        for k in summed:
            actual=matched(result['H638_alternating'],result[k])
            assert actual==c['matched'][k]
            for name in actual:
                summed[k][name]+=actual[name]
    assert totals==record['total']['wins']
    assert summed==record['total']['matched']
    assert totals=={'H196':138,'H314_low':160,'H348_conserve':160,
                    'H638_alternating':129}
    assert summed['H196']['rescues']==94 and summed['H196']['regressions']==103
    assert abs(exact_p(94,103)-0.5688053291137507)<1e-12
    return {'wins':totals,'paired':summed,
            'H638_vs_H196_exact_p':exact_p(94,103)}


class H638ArchiveAudit(unittest.TestCase):
    def test_full_literal_original_flags(self):
        self.assertEqual(audit()['wins']['H638_alternating'],129)

    def test_detects_mutated_source_records(self):
        record=json.loads(SOURCE.read_text())
        c=record['cohorts'][0]
        h=c['flags_hex']['H638_alternating']
        original=c['wins']['H638_alternating']
        tampered=decode(('00' if h[:2]=='01' else '01')+h[2:])
        self.assertNotEqual(sum(tampered),original)
        with self.assertRaises(AssertionError):
            decode(h[:-2]+'02')


if __name__=='__main__':
    print('ARCHIVE_AUDIT '+json.dumps(audit(),sort_keys=True))
    unittest.main()
