# Prospect Configs

Each file in this folder is a prospect-specific copy of [`../products.template.json`](../products.template.json).

## Creating a new prospect config

1. Copy `products.template.json` into this folder as `<prospect-slug>.json` (e.g. `acme-co.json`).
2. Update `brand_name`, `products`, and `colors` to match the prospect.
3. Keep the same JSON shape (`id`, `name`, `category`, `subcategory`, `sku`, `price` for each product) so the generator script keeps working without code changes.
4. Regenerate the sample data and theme files (see [`../../README.md`](../../README.md) for the commands).

Do not edit `products.template.json` itself for a specific prospect — it stays as the neutral base template.
