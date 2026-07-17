from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    generic_name = fields.Char(string="Generic Name")
    fda_category = fields.Char(string="FDA Category")
    therapeutic_category = fields.Char(string="Therapeutic Category")
    anatomy_category = fields.Char(string="Anatomy Category")
    pharma_country_of_origin = fields.Char(string="Country of Origin")
    pack_size = fields.Char(string="Pack Size")
    fda_code = fields.Char(string="FDA Code")
