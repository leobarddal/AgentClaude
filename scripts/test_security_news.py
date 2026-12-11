import unittest
from security_news import allowed, DOMAINS
class Links(unittest.TestCase):
    def test_allowlist(self):
        hosts = DOMAINS['CSB - Notícias']
        self.assertTrue(allowed('https://www.csb.gov/research/test', hosts))
        for url in ['http://www.csb.gov/a','https://www.csb.gov.evil.example/a','https://www.csb.gov@evil.example/a','https://evil.example@www.csb.gov/a','https://www.csb.gov:444/a','javascript:alert(1)']:
            self.assertFalse(allowed(url, hosts), url)
if __name__ == '__main__':
    unittest.main()
