# Using Markup by Attribute for WooCommerce

Markup-by-Attribute lets you add price adjustments to global attribute terms. When you set variation prices, the markups are automatically applied.

## Before You Begin

This guide assumes familiarity with:
- **WooCommerce Global Attributes** - Attributes like "Size" or "Color" that can be reused across products. See [Managing Product Taxonomies](https://docs.woocommerce.com/document/managing-product-taxonomies/#section-6) in the WooCommerce documentation.
- **Variable Products** - Products with variations based on attributes. See [Variable Product](https://docs.woocommerce.com/document/variable-product/) in the WooCommerce documentation.

If you're new to these concepts, set up a few variable products first to get the hang of it. We'll wait.

## Three Easy Steps

### 1. Add Markups to Global Attribute Terms

When creating or editing global attribute terms, add the markup value in the **Markup** field.

<a target="_blank" href="images/add-new-attribute.png"><img src="images/add-new-attribute.png" width=45%></a>
<a target="_blank" href="images/edit-attribute.png"><img src="images/edit-attribute.png" width=45%></a>
_(Click to enlarge, use [Back] to return)._

Examples of valid markup values: `-5`, `5.95`, `+5.678`, `7.5%`, `-12%`

### 2. Create Product Variations

Create variations for your variable product as you normally would. Using **Create variations from all attributes** is the easiest way to ensure you have all combinations.

<a target="_blank" href="images/create-variations.png"><img src="images/create-variations.png" width=48%></a>
_(Click to enlarge, use [Back] to return)._

_**TIP:**_ Avoid variations with "Any" in an attribute that has markups. WooCommerce may choose the "Any" variation regardless of more specific matches.

### 3. Set Variation Prices

Use the **Set regular price** bulk action on the Variations tab. Enter your base price, and Markup-by-Attribute will apply the appropriate markups to each variation.

For detailed instructions on setting prices, including sale prices and viewing base prices, see **[Applying Markups to Prices](Usage-(Apply-Markups))**.

## When Markups Change

If you change a markup value on an attribute term—to correct an error, adjust for cost changes, or seasonal pricing—existing product prices won't automatically update. You need to reapply the markups.

Common scenarios:
- You corrected a typo in a markup value
- Material costs changed and you need to adjust markups
- Seasonal adjustments to pricing
- You added markups to an attribute that didn't have them before

See **[Reapplying Markups](Usage-(Reapply-Markups))** for how to update existing product prices.
