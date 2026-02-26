{
    'name': 'HR Production Certification',
    'version': '15.0.1.0.0',
    'category': 'Human Resources',
    'summary': 'Kelola sertifikat karyawan produksi & integrasi dengan MRP Work Center',
    'description': """
Kelola sertifikat karyawan produksi di Odoo.
Fitur:
- Pencatatan sertifikat karyawan (nama, tanggal berlaku, tanggal kadaluarsa)
- Hubungan sertifikat dengan Work Center (mrp.workcenter)
- Validasi otomatis saat penugasan karyawan di Manufacturing Order
- Hak akses: HR Manager (CRUD), user biasa (read-only)
    """,
    'author': 'PT Teka P&T International.',
    'website': '',
    'depends': ['hr', 'mrp'],
    'data': [
        'security/hr_production_certification_security.xml',
        'security/ir.model.access.csv',
        'data/demo_data.xml',
        'views/hr_production_certification_views.xml',
        'views/mrp_production_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
