# Product Information Extension

![Odoo 19](https://img.shields.io/badge/Odoo-19.0-875A7B?style=flat-square)
![License](https://img.shields.io/badge/License-LGPL--3-blue?style=flat-square)
![Category](https://img.shields.io/badge/Category-Inventory-4ECDC4?style=flat-square)

Add pharmaceutical and regulatory product information to Odoo 19 product templates.

## Fields

- Generic Name
- FDA Category
- Therapeutic Category
- Anatomy Category
- Country of Origin
- Pack Size
- Internal Code
- FDA Code

FDA Category, Therapeutic Category, and Anatomy Category are controlled selection fields. Their stored values use lowercase snake_case keys such as `anti_bactrial`, while the product form displays the original business labels such as **Anti Bactrial**.

## Form Layout

- Shows Generic Name after Quantity On Hand.
- Moves Category below Generic Name and places the FDA and category fields after it.
- Shows Country of Origin and Pack Size after Purchase Taxes.
- Replaces the form's Reference widget with Internal Code while preserving the original `default_code` model field and stored data.
- Shows FDA Code after Internal Code and before Barcode.

## Dependencies

- `product`
- `stock`
- `account`

## Installation

1. Place the module in the custom addons path.
2. Update the Apps list in Odoo.
3. Install **Product Information Extension**.

## Validation

```bash
docker exec odoo_19 odoo -d THA -u tha_product_info_ext --stop-after-init
docker restart odoo_19
```

Verify the module load in `logs/server.log`, then save and reload a product with values in all eight fields.

## License

This module is licensed under `LGPL-3`.
