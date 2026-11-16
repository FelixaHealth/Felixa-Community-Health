"""The line at the top of the results pages: what chat was analysed, from where, how many comments and members, and the time frame. Run with:

    python3 -m unittest tests.test_scope -v
"""
import datetime as dt
import unittest

import analysis
from tests.test_app import AppCase

CSV = ('timestamp,author,channel,message\n'
       '2026-11-02T09:00:00,Mia,#general,Good morning everyone\n'
       '2026-11-02T09:05:00,Jonas,#general,Morning Mia\n'
       '2026-11-04T10:00:00,Priya,#raids,Raid tonight at eight\n'
       '2026-11-09T18:00:00,Mia,#general,Thanks all for a great week\n')


class Scope(AppCase):
    def chat(self, name='Scope Co', incognito=False):
        aid = self.new_analysis(name=name)
        self.upload(aid, ('guild.csv', CSV.encode(), 'text/csv'))
        with self.store.db() as c:
            for u in self.store.units_for(aid):
                for a in analysis.ATTRIBUTES:
                    c.execute('INSERT INTO unit_ratings(unit_id,attribute,rating,rationale) VALUES(?,?,?,?)', (u['id'], a, 0, ''))
        analysis.calculate_metrics(aid)
        self.store.update_analysis(aid, rated_units_total=4, model_used='qwen2.5:7b', status='analyzed', **({'incognito': 1} if incognito else {}))
        return aid

    def test_the_numbers(self):
        aid = self.chat()
        s = self.store.scope(aid)
        self.assertEqual((s['comments'], s['members'], s['members_known'], s['source_count']), (4, 3, True, 2))
        self.assertEqual((s['first'], s['last']), (dt.date(2026, 11, 2), dt.date(2026, 11, 9)))
        self.assertEqual(s['span'], '8 days')
        self.assertEqual([x['name'] for x in s['sources']], ['#general', '#raids'])

    def test_the_page_says_what_was_analysed(self):
        aid = self.chat(name='Night Owls')
        for url in (f'/analysis/{aid}/results', f'/analysis/{aid}/results/health'):
            page = self.client.get(url)
            self.assertEqual(page.status_code, 200, url)
            body = page.text[page.text.index('class="scope"'):]
            body = body[:body.index('</section>')]
            for needle in ('Night Owls', '#general, #raids', 'Comments', '>4<', 'Members', '>3<', 'Timeframe', 'Nov 2 to Nov 9, 2026', '8 days'):
                self.assertIn(needle, body, (url, needle))

    def test_the_workplace_home_says_it_too(self):
        aid = self.chat(name='Home Co')
        page = self.client.get(f'/?w={aid}')
        self.assertEqual(page.status_code, 200)
        body = page.text[page.text.index('class="scope"'):]
        body = body[:body.index('</section>')]
        for needle in ('Home Co', '#general, #raids', 'Comments', 'Members', 'Timeframe'):
            self.assertIn(needle, body, needle)

    def test_incognito_counts_the_sources_and_members_but_names_none_and_shows_no_clock_time(self):
        aid = self.chat(name='Hidden Co', incognito=True)
        s = self.store.scope(aid)
        self.assertEqual((s['sources'], s['source_count'], s['members']), ([], 2, 3))
        page = self.client.get(f'/analysis/{aid}/results')
        body = page.text[page.text.index('class="scope"'):]
        body = body[:body.index('</section>')]
        self.assertNotIn('#general', body)
        for name in ('Mia', 'Jonas', 'Priya'):
            self.assertNotIn(name, body)
        self.assertNotRegex(body, r'\b\d{1,2}:\d{2}\b')
        self.assertIn('2 sources', body)

    def test_nothing_unknown_is_invented(self):
        aid = self.new_analysis(name='Plain Co')
        self.store.add_units(aid, [{'text': 'hello there friend', 'source': 'Pasted text'}, {'text': 'good morning to you', 'source': 'Pasted text'}], 'TEST')
        s = self.store.scope(aid)
        self.assertEqual((s['comments'], s['first'], s['span']), (2, None, ''))
        self.assertFalse(s['members_known'])


if __name__ == '__main__':
    unittest.main()
