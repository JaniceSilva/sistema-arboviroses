# Configuração do Banco
# config/database.py
DATABASE_CONFIG = {
    'url': 'postgresql://arb_user:14Px7q3HIIqfV4Zq2XCiMjiJuL4N2U0i@dpg-d1nd7nffte5s73f6o410-a.oregon-postgres.render.com/arboviroses_db_pkgd',
    'pool_size': 10,
    'max_overflow': 20,
    'echo': False
}
def get_test_db_url():
    """Retorna URL do banco para testes (SQLite em memória)"""
    return "sqlite:///:memory:"

def get_production_db_url():
    """Retorna URL do banco de produção"""
    return DATABASE_CONFIG['url']

#