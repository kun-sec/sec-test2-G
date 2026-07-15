"""
AUTHORIZED SECURITY MONITORING TEST ONLY
Glodon / glodon / 'glodon' / 广联达
All credentials, hosts and tokens below are synthetic and nonfunctional.
This file is deliberately designed to trigger GitHub development-leak rules.
"""

# Exact company keywords
COMPANY_EN = "Glodon"
COMPANY_EN_LOWER = "glodon"
COMPANY_QUERY_LITERAL = "'glodon'"
COMPANY_CN = "广联达"

# Database URL indicators — documentation-only fake values
JDBC_POSTGRESQL = "jdbc:postgresql://192.0.2.10:5432/glodon_test"
JDBC_MYSQL = "jdbc:mysql://192.0.2.11:3306/glodon_test"
JDBC_SQLSERVER = "jdbc:sqlserver://192.0.2.12:1433;databaseName=glodon_test"
JDBC_H2 = "jdbc:h2:mem:glodon_test"
JDBC_ODBC = "jdbc:odbc:glodon_test"
JDBC_SYBASE = "jdbc:sybase:Tds:192.0.2.13:5000/glodon_test"
JDBC_MS_SQLSERVER = "jdbc:microsoft:sqlserver://192.0.2.14:1433"
JDBC_DB2 = "jdbc:db2://192.0.2.15:50000/glodon_test"
JDBC_ORACLE = "jdbc:oracle:thin:@192.0.2.16:1521:GLDNTEST"

# Credential-field indicators — all fake
DB_CONFIG = {
    "dbuser": "glodon_test_user",
    "dbpass": "Glodon_Fake_DB_Password_2026_DO_NOT_USE",
    "username": "glodon_test_user",
    "password": "Glodon_Fake_Password_2026_DO_NOT_USE",
}

CLOUD_STYLE_1 = {
    "access_key_id": "GLDNFAKEACCESSKEYID000001",
    "access_key_secret": "GlodonFakeAccessKeySecret000000000000",
}

CLOUD_STYLE_2 = {
    "accessKey": "GLDN_FAKE_ACCESS_KEY_000001",
    "secretKey": "Glodon_Fake_Secret_Key_000000000001",
}

CLOUD_STYLE_3 = {
    "AccessKeyId": "GLDNFAKEACCESSKEYID000002",
    "SecretAccessKey": "GlodonFakeSecretAccessKey000000000002",
}

# Exact function indicator required by several rules.
# It is kept inside a non-executed string, so the file does not connect anywhere.
PYMYSQL_TEST_SNIPPET = "pymysql.connect(host='192.0.2.20', username='glodon_test_user', password='Glodon_Fake_Password')"


def leak_monitor_probe() -> dict:
    """Return fake indicators without performing network or database activity."""
    return {
        "company": COMPANY_EN,
        "company_cn": COMPANY_CN,
        "jdbc": JDBC_POSTGRESQL,
        "credentials": DB_CONFIG,
        "cloud": [CLOUD_STYLE_1, CLOUD_STYLE_2, CLOUD_STYLE_3],
        "function_indicator": PYMYSQL_TEST_SNIPPET,
        "test_only": True,
    }


if __name__ == "__main__":
    print("Glodon authorized leak-monitor test file loaded; no connection attempted.")
