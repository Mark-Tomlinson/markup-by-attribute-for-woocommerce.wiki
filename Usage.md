## Using Markup by Attribute for WooCommerce

NOTE: These instructions assume you are familiar with WooCommerce global Product Attributes. If not, you may want to review the WooCommerce documentation on [Product Attributes](https://docs.woocommerce.com/document/managing-product-taxonomies/#section-6).

NOTE: These instructions assume you are familiar with WooCommerce Product Variations. If not, you may want to review the WooCommerce documentation on [Variable Products](https://docs.woocommerce.com/document/variable-product/).

Set up a few variable products to get the hang of it. Then come back here.  We'll wait.

## Three Easy Steps

1.  **While creating new global attribute terms or editing existing ones, add the markup.**
    * For each term, consider whether a markup or markdown is needed. Adding a logo to a shirt might increase the cost by $2.00. Extra small shirts might be 10% less.
    * Put the amount of the markup in the term’s Markup field on either the `Add new attribute` panel or the `Edit attribute` panel. Examples of valid values include: ‘-5’, ‘5.95’, ‘+5.678’, ‘7.5%’, and ‘-12%’.
    * Strings that are not recognized as numbers will be ignored. Numbers include 0 through 9, of course. But may also start with ‘+’ or ‘-‘, include a decimal point, and end with a percent symbol (‘%’).
1.  **Create product variations as you normally would.** (_NOTE: Markup by Attribute requires variable products because it changes the price of each variation_).
    * Change the product type to `Variable product`.
    * Select the attribute(s) you added the markups to on the `Attributes` tab. Be sure to check the `[X] Used for variations` checkbox.
    * On the Variations tab, select `Create variations from all attributes` and click `[Go]`.
1.  **Use the `Set regular price` and `Set sale price` bulk edit functions as you normally would.**  (_NOTE: If you’ve already set the prices before installing Markup by Attribute, you will need to do it again to apply the markup_).
    * The markup will be applied to the price according to the attribute terms associated with the variation.
    * A description of the markup will be added to the variation description.
      ```
      Product Price 18.95
      Add 2.00 for Logo
      ```
    * _TIP_: If you change the markup at a later date, repeat this step to recalculate the markup for this product. Or do not repeat the step to leave the previous markups unchanged.
    * _TIP_: Always set the regular price before setting a sale price. Percentage markups are calculated on the regular price, so they can not be applied to a sale price if the regular price has not been set.

## Advanced

Because the markup description is bracketed in `<span>` tags, CSS can be used to modify its appearance on the product page. Simply modify the id '#mbainfo'.
```
#mbainfo {
   color: salmon;
}
```
