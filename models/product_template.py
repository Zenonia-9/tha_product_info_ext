from odoo import fields, models


FDA_CATEGORY_SELECTION = [
    ("pom", "POM"),
    ("otc", "OTC"),
    ("ndc", "NDC"),
    ("scd", "SCD"),
    ("fs", "FS"),
]

THERAPEUTIC_CATEGORY_SELECTION = [
    ("anti_bacterial", "Anti Bacterial"),
    ("anti_fungal", "Anti Fungal"),
    ("anti_virus", "Anti Virus"),
    ("anti_helminth", "Anti Helminth"),
    ("anti_hypertensive", "Anti Hypertensive"),
    ("anti_diabetic", "Anti Diabetic"),
    ("anti_anaemic", "Anti Anaemic"),
    ("anticoagulant", "Anticoagulant"),
    ("antiphychotic", "Antiphychotic"),
    ("multivitamins_minerals_aminocid", "Multivitamins, Minerals & Aminocid"),
    ("fluid_electrolytes_supplements", "Fluid & Electrolytes Supplements"),
    ("nsaid", "NSAID"),
    ("anti_asthmatic", "Anti Asthmatic"),
    ("antacids", "Antacids"),
    ("steroids", "Steroids"),
    ("antipyretic", "Antipyretic"),
    ("anti_ischaemic", "Anti Ischaemic"),
    ("hormone", "Hormone"),
    ("anagesic", "Anagesic"),
    ("platelet_count_supporter", "Platelet count supporter"),
    ("osmotic_diuretic", "Osmotic Diuretic"),
    ("nootropic_agent", "Nootropic Agent"),
    ("artificial_tear", "Artificial Tear"),
    ("anti_hepatic_encephalopathy_agent", "Anti-Hepatic Encephalopathy Agent"),
    ("antiulcer", "Antiulcer"),
    ("antifibrinolytic_agent", "Antifibrinolytic Agent"),
]

ANATOMY_CATEGORY_SELECTION = [
    ("cardiovascular", "Cardiovascular"),
    ("respiratory", "Respiratory"),
    ("gastrointestinal", "Gastrointestinal"),
    ("neuromuscular", "Neuromuscular"),
    ("hepato_biliary", "Hepato Biliary"),
    ("obstetric_gynaecology", "Obstetric & Gynaecology"),
    ("renal_urological", "Renal & Urological"),
    ("dermatogical", "Dermatogical"),
    ("opthamology", "Opthamology"),
    ("ent", "ENT"),
    ("bone_joint_tissue", "Bone & Joint Tissue"),
    ("mental", "Mental"),
    ("others", "Others"),
    ("endocrinology", "Endocrinology"),
]


class ProductTemplate(models.Model):
    _inherit = "product.template"

    generic_name = fields.Char(string="Generic Name")
    fda_category = fields.Selection(
        selection=FDA_CATEGORY_SELECTION,
        string="FDA Category",
    )
    therapeutic_category = fields.Selection(
        selection=THERAPEUTIC_CATEGORY_SELECTION,
        string="Therapeutic Category",
    )
    anatomy_category = fields.Selection(
        selection=ANATOMY_CATEGORY_SELECTION,
        string="Anatomy Category",
    )
    pharma_country_of_origin = fields.Char(string="Country of Origin")
    pack_size = fields.Char(string="Pack Size")
    internal_code = fields.Char(string="Internal Code")
    fda_code = fields.Char(string="FDA Code")
