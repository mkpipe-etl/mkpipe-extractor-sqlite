import os

from mkpipe.spark import JdbcExtractor

JAR_PACKAGES = ['org.xerial:sqlite-jdbc:3.47.1.0']


class SqliteExtractor(JdbcExtractor, variant='sqlite'):
    driver_name = 'sqlite'
    driver_jdbc = 'org.sqlite.JDBC'

    def detect_tz_aware(self, table, spark):
        # SQLite has no timezone-aware column types.
        return False

    def build_jdbc_url(self):
        db_path = self.connection.extra.get('db_path', self.database or 'data.db')
        db_path = os.path.abspath(db_path)
        return f'jdbc:sqlite:{db_path}'
