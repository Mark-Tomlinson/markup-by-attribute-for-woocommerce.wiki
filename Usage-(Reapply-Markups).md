# Reapplying Markups

When you change a markup value on an attribute term, existing product prices don't automatically update. You need to reapply markups to recalculate prices with the new values.

Markup-by-Attribute provides three ways to do this, depending on how many products you need to update.

## Bulk Action on All Products Page

Use this method to update multiple products at once.

1. Go to **Products** → **All Products**
2. Select the variable products you want to update (use the checkbox column)
3. Choose **Reapply Markups** from the Bulk Actions dropdown
4. Click **Apply**

[TODO: screenshot - bulk-action-reapply-markups.png]
_(Click to enlarge, use [Back] to return)._

The plugin will recalculate prices for all selected products using their stored base prices and current markup values.

_**TIP:**_ Use the Attributes column filter to find all products using a specific attribute you've changed.

## Reprice Icon on Individual Products

Use this method to quickly update a single product without opening it.

On the All Products page, variable products with markup-enabled attributes show a **⟳** icon in the Attributes column. Hover over it to see the base price, then click to reapply markups.

[TODO: screenshot - reprice-icon.png]
_(Click to enlarge, use [Back] to return)._

## Variation Bulk Action (Single Product)

Use this method when editing a product and you want to update its prices.

1. Edit the variable product
2. Go to the **Variations** tab
3. Select **Reapply markups to prices** from the bulk actions dropdown
4. Click **Go**

[TODO: screenshot - variation-bulk-action-reapply.png]
_(Click to enlarge, use [Back] to return)._

This recalculates all variation prices using the base price and current markup values.

## When to Use Each Method

| Situation | Best Method |
|-----------|-------------|
| Changed a markup, need to update many products | Bulk Action on All Products |
| Quick update to one product from the list | ⟳ Reprice Icon |
| Already editing a product | Variation Bulk Action |
| Updating all products with a specific attribute | Bulk Action + Attribute Filter |
