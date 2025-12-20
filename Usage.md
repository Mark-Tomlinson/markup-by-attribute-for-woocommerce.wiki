# Using Markup by Attribute for WooCommerce

_**NOTE:**_ These instructions assume you are familiar with WooCommerce global Product Attributes. If not, you may want to review the WooCommerce documentation on [Product Attributes](https://docs.woocommerce.com/document/managing-product-taxonomies/#section-6).

_**NOTE:**_ These instructions assume you are familiar with WooCommerce Product Variations. If not, you may want to review the WooCommerce documentation on [Variable Products](https://docs.woocommerce.com/document/variable-product/).  

Set up a few variable products to get the hang of it. Then come back here.  We'll wait.  

[Three Easy Steps](#three-easy-steps)
  1. [While creating new global attribute options or editing existing ones, add the markup.](#1-while-creating-new-global-attribute-options-or-editing-existing-ones-add-the-markup)
  1. [Create product variations as you normally would.](#2-create-product-variations-as-you-normally-would)
  1. [Use the `Set regular price` and `Set sale price` bulk edit functions as you normally would.](#3-use-the-set-regular-price-and-set-sale-price-bulk-edit-functions-as-you-normally-would)

[Reapplying Markups](#reapplying-markups) - Update prices after changing markup values  

## Three Easy Steps
option
### 1. While creating new global attribute options or editing existing ones, add the markup.
* If the option needs a markup, put the amount of the markup in the option's Markup field on either the `Add new attribute` panel or the `Edit attribute` panel.  
<a target="_blank" href="images/add-new-attribute.png"><img src="images/add-new-attribute.png" width=45%></a>
<a target="_blank" href="images/edit-attribute.png"><img src="images/edit-attribute.png" width=45%></a>  
_(Click to enlarge, use [Back] to return)._  ****
* Examples of valid values include: ‘-5’, ‘5.95’, ‘+5.678’, ‘7.5%’, and ‘-12%’.

### 2. Create product variations as you normally would.
* Markup by Attribute requires variable products because it changes the price of each variation.
* Using `Create variations from all attributes` is the easiest way to ensure you have all combinations.  
<a target="_blank" href="images/create-variations.png"><img src="images/create-variations.png" width=48%></a>  
_(Click to enlarge, use [Back] to return)._  
* _**TIP:**_ Do not have a variation with “Any” in an attribute with a markup because WooCommerce will choose the “Any” variation regardless of others that may exist. (So if XX-Large is 5% more, you cannot have one variation for “XX-Large” and another for “Any size” to cover the rest because WooCommerce assumes Any includes XX-Large.)

### 3. Use the `Set regular price` and `Set sale price` bulk edit functions as you normally would.  

<a target="_blank" href="images/bulk-edit-dropdown.png"><img src="images/bulk-edit-dropdown.png" width=48%></a>
<a target="_blank" href="images/bulk-edit-result.png"><img src="images/bulk-edit-result.png" width=48%></a>  
_(Click to enlarge, use [Back] to return)._  
* The markup will be applied to the price according to the attribute options associated with the variation.
* A description of the markup will be added to the variation description.
```
Product Price 18.95
Add 2.00 for Logo
```
* _**NOTE:**_ If you’ve already set the prices before installing Markup by Attribute, you will need to do it again to apply the markup.
* _**TIP:**_ If you change the markup later, repeat this step to recalculate the markup for this product. Or do not repeat the step to leave the previous markups unchanged.
* _**TIP:**_ Always set the regular price before setting a sale price. Percentage markups are calculated on the regular price, so they cannot be applied to a sale price if the regular price has not been set.

## Reapplying Markups

When you change a markup value on an attribute term, existing product prices don't automatically update. You need to reapply markups to recalculate prices with the new values.

Markup-by-Attribute provides three ways to do this, depending on how many products you need to update.

### Bulk Action on All Products Page

Use this method to update multiple products at once.

1. Go to **Products** → **All Products**
2. Select the variable products you want to update (use the checkbox column)
3. Choose **Reapply Markups** from the Bulk Actions dropdown
4. Click **Apply**

[TODO: screenshot - bulk-action-reapply-markups.png]
_(Click to enlarge, use [Back] to return)._

The plugin will recalculate prices for all selected products using their stored base prices and current markup values.

_**TIP:**_ Use the Attributes column filter to find all products using a specific attribute you've changed.

### Reprice Icon on Individual Products

Use this method to quickly update a single product without opening it.

On the All Products page, variable products with markup-enabled attributes show a **⟳** icon in the Attributes column. Hover over it to see the base price, then click to reapply markups.

[TODO: screenshot - reprice-icon.png]
_(Click to enlarge, use [Back] to return)._

### Variation Bulk Action (Single Product)

Use this method when editing a product and you want to update its prices.

1. Edit the variable product
2. Go to the **Variations** tab
3. Select **Reapply markups to prices** from the bulk actions dropdown
4. Click **Go**

[TODO: screenshot - variation-bulk-action-reapply.png]
_(Click to enlarge, use [Back] to return)._

This recalculates all variation prices using the base price and current markup values.

### When to Use Each Method

| Situation | Best Method |
|-----------|-------------|
| Changed a markup, need to update many products | Bulk Action on All Products |
| Quick update to one product from the list | ⟳ Reprice Icon |
| Already editing a product | Variation Bulk Action |
| Updating all products with a specific attribute | Bulk Action + Attribute Filter |
