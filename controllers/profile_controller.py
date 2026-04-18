from models.developer import Developer


def profile():
    return Developer(
        name='JJ Velásquez',
        role='Desarrollador Full Stack',
        company='AS-TECSUP',
        location='Lima, Perú',
        skills=['Python', 'Flask', 'SQL', 'APIs REST', 'Docker'],
        bio='Apasionado por crear aplicaciones web limpias, mantenibles y fáciles de escalar.'
    )