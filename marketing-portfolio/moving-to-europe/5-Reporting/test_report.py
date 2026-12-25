"""Run in 5-Reporting with python -m unittest -v."""
import unittest,json
from datetime import date
from pathlib import Path
from report import validate,summary,report,ratio,planning,columns
class TestReport(unittest.TestCase):
    def setUp(self):
        self.d=json.loads(Path('demo.json').read_text())
        self.q=json.loads(Path('queue.json').read_text())
        self.start=date(2027,1,11)
    def test_total(self):
        t=summary(self.d)
        for v in ['40,400','809 of 6,172','270 of 342','51.7%','HOLD','2.77']:self.assertIn(v,t)
    def test_month(self):
        t=report(self.d,'2026-10')
        for v in ['7,700','20','60.6%','Germany','Portugal']:self.assertIn(v,t)
    def test_zero(self):
        self.assertEqual(ratio(0,0),'n/a')
        z={**self.d[0],**dict.fromkeys(columns,0)}
        self.assertIn('n/a',summary([z]))
    def test_coverage(self):
        self.assertIn('incomplete',report(self.d[:1],'2026-05'))
        with self.assertRaises(ValueError):report(self.d,'2027-01')
    def test_duplicate(self):
        with self.assertRaises(ValueError):validate(self.d+self.d)
    def test_extra_field(self):
        with self.assertRaises(ValueError):validate([{**self.d[0],'email':'invalid'}])
    def test_invalid_counts(self):
        for k,v in [('Held',9999),('Sessions',-1),('TaxDownloads',999),('FileB',9999),('LandA',88888),('Qualified',2.1),('Booked',True)]:
            with self.assertRaises(ValueError):validate([{**self.d[0],k:v}])
    def test_calendar(self):
        ics,links=planning(self.q,self.start)
        self.assertEqual(ics.count('BEGIN:VEVENT'),8)
        self.assertEqual(ics.count('STATUS:TENTATIVE'),8)
        self.assertEqual(links.count('https://example.invalid/'),7)
        self.assertIn('20270111',ics)
        self.assertNotIn('ATTENDEE',ics)
    def test_blocked(self):
        self.q[0]['status']='hold'
        self.assertEqual(planning(self.q,self.start)[0].count('BEGIN:VEVENT'),7)
    def test_content_id(self):
        self.q[0]['item']='bad value'
        with self.assertRaises(ValueError):planning(self.q,self.start)
if __name__=='__main__':unittest.main()

