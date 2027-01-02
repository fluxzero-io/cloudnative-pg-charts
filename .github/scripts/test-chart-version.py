import unittest

from chart_version import next_chart


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        self.chart = {'version': '1.2.9', 'appVersion': '1.31.0-fz.15.1',
                      'annotations': {'fluxzero.io/upstream-chart-version': '0.30.0'}}

    def test_wait_for_a_real_update_before_switching_version_scheme(self):
        legacy = {'version': '0.30.0-fz.1', 'appVersion': self.chart['appVersion']}
        self.assertIsNone(next_chart(legacy, '0.30.0', legacy['appVersion']))
        self.assertEqual(next_chart(legacy, '0.30.0', '1.31.0-fz.16.1'), '1.0.0')

    def test_operator_and_chart_can_advance_independently(self):
        self.assertIsNone(next_chart(self.chart, '0.30.0', self.chart['appVersion']))
        self.assertEqual(next_chart(self.chart, '0.30.0', '1.31.0-fz.17.1'), '1.2.10')
        self.assertEqual(next_chart(self.chart, '0.30.1', self.chart['appVersion']), '1.2.10')
        self.assertEqual(next_chart(self.chart, '0.31.0', '1.32.0-fz.19.1'), '1.3.0')
        self.assertEqual(next_chart(self.chart, '1.0.0', '1.32.1-fz.20.1'), '2.0.0')

    def test_reject_downgrades_and_missing_provenance(self):
        for base, app in [('0.29.2', '1.31.1-fz.16.1'), ('0.30.0', '1.30.3-fz.16.1'),
                          ('0.30.0', '1.31.0-fz.9.2')]:
            with self.assertRaises(ValueError):
                next_chart(self.chart, base, app)
        del self.chart['annotations']
        with self.assertRaises(KeyError):
            next_chart(self.chart, '0.30.0', '1.31.0-fz.16.1')


if __name__ == '__main__':
    unittest.main()
