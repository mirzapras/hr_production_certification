from odoo import api, fields, models
from odoo.exceptions import ValidationError


class HrProductionCertification(models.Model):
    _name = 'hr.production.certification'
    _description = 'Sertifikat Produksi Karyawan'
    _order = 'date_expired desc'

    name = fields.Char('Nama Sertifikat', required=True)
    employee_id = fields.Many2one('hr.employee', string='Karyawan', required=True, ondelete='cascade')
    workcenter_id = fields.Many2one('mrp.workcenter', string='Work Center', required=True)
    date_issued = fields.Date('Tanggal Berlaku', required=True, default=fields.Date.today)
    date_expired = fields.Date('Tanggal Kadaluarsa', required=True)
    status = fields.Selection([
        ('berlaku', 'Berlaku'),
        ('kadaluarsa', 'Kadaluarsa'),
    ], string='Status', compute='_compute_status', store=True)

    @api.depends('date_expired')
    def _compute_status(self):
        today = fields.Date.today()
        for rec in self:
            if rec.date_expired and rec.date_expired < today:
                rec.status = 'kadaluarsa'
            else:
                rec.status = 'berlaku'

    @api.constrains('date_issued', 'date_expired')
    def _check_dates(self):
        for rec in self:
            if rec.date_expired and rec.date_issued and rec.date_expired < rec.date_issued:
                raise ValidationError("Tanggal kadaluarsa tidak boleh lebih awal dari tanggal berlaku.")
