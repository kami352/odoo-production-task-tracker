from odoo import models, fields

class ProductionTask(models.Model):
    _name = 'production.task'
    _description = 'Manufacturing Task'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'priority desc, deadline asc'

    name = fields.Char(string='Task Name', required=True, tracking=True)
    deadline = fields.Datetime(string='Deadline', tracking=True)
    user_id = fields.Many2one(
        'res.users', 
        string='Assigned To', 
        tracking=True
    )
    priority = fields.Selection(
        [('0', 'Low'), 
         ('1', 'Medium'), 
         ('2', 'High')],
        string='Priority',
        default='0',
        tracking=True
    )
    department = fields.Selection(
        [('production', 'Production'),
         ('qc', 'Quality Control'),
         ('maintenance', 'Maintenance')],
        string='Department',
        required=True,
        tracking=True
    )
    state = fields.Selection(
        [('draft', 'Draft'),
         ('in_progress', 'In Progress'),
         ('done', 'Done'),
         ('cancel', 'Cancelled'),
         ('postponed', 'Postponed')],
        string='Status',
        default='draft',
        tracking=True
    )
    active = fields.Boolean(default=True)

    def action_done(self):
        self.write({'state': 'done'})

    def action_cancel(self):
        self.write({'state': 'cancel'})

    def action_postpone(self):
        self.write({'state': 'postponed'})

    def action_reset(self):
        self.write({'state': 'draft'})