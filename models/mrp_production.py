from odoo import api, fields, models
from odoo.exceptions import ValidationError


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    employee_id = fields.Many2one(
        'hr.employee', string='Operator',
        states={'done': [('readonly', True)], 'cancel': [('readonly', True)]},
    )
    workcenter_id = fields.Many2one(
        'mrp.workcenter', string='Work Center',
        states={'done': [('readonly', True)], 'cancel': [('readonly', True)]},
    )

    @api.constrains('employee_id', 'workcenter_id')
    def _check_employee_certification(self):
        for production in self:
            if not production.employee_id or not production.workcenter_id:
                continue
            today = fields.Date.today()
            cert = self.env['hr.production.certification'].search([
                ('employee_id', '=', production.employee_id.id),
                ('workcenter_id', '=', production.workcenter_id.id),
                ('date_issued', '<=', today),
                ('date_expired', '>=', today),
            ], limit=1)
            if not cert:
                raise ValidationError(
                    "Karyawan '%s' tidak memiliki sertifikat yang valid untuk Work Center '%s'. "
                    "Pastikan karyawan memiliki sertifikat yang masih berlaku."
                    % (production.employee_id.name, production.workcenter_id.name))
