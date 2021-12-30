# Using Markup by Attribute for WooCommerce

_**NOTE:**_ These instructions assume you are familiar with WooCommerce global Product Attributes. If not, you may want to review the WooCommerce documentation on [Product Attributes](https://docs.woocommerce.com/document/managing-product-taxonomies/#section-6).

_**NOTE:**_ These instructions assume you are familiar with WooCommerce Product Variations. If not, you may want to review the WooCommerce documentation on [Variable Products](https://docs.woocommerce.com/document/variable-product/).  

Set up a few variable products to get the hang of it. Then come back here.  We'll wait.  

[Three Easy Steps](#three-easy-steps)  
  1. [While creating new global attribute options or editing existing ones, add the markup.](#1-while-creating-new-global-attribute-options-or-editing-existing-ones-add-the-markup)  
  1. [Create product variations as you normally would.](#2-create-product-variations-as-you-normally-would)  
  1. [Use the `Set regular price` and `Set sale price` bulk edit functions as you normally would.](#3-use-the-set-regular-price-and-set-sale-price-bulk-edit-functions-as-you-normally-would)  

## Three Easy Steps
option
### 1. While creating new global attribute options or editing existing ones, add the markup.
* If the option needs a markup, put the amount of the markup in the option's Markup field on either the `Add new attribute` panel or the `Edit attribute` panel.  
<a target="_blank" href="https://user-images.githubusercontent.com/14809884/147789831-ac904620-dcb5-4764-9437-3563657d0830.png"><img src="https://user-images.githubusercontent.com/14809884/147789831-ac904620-dcb5-4764-9437-3563657d0830.png" width=45%></a>
<a target="_blank" href="https://user-images.githubusercontent.com/14809884/147789846-384d72cb-d794-4df7-980f-5be84d3f4b9c.png"><img src="https://user-images.githubusercontent.com/14809884/147789846-384d72cb-d794-4df7-980f-5be84d3f4b9c.png" width=45%></a>  
_(Click to enlarge, use [Back] to return)._  ****
* Examples of valid values include: ‘-5’, ‘5.95’, ‘+5.678’, ‘7.5%’, and ‘-12%’.

### 2. Create product variations as you normally would.
* Markup by Attribute requires variable products because it changes the price of each variation.
* Using `Create variations from all attributes` is the easiest way to ensure you have all combinations.  
<a target="_blank" href="https://user-images.githubusercontent.com/14809884/80020188-3bba8480-849e-11ea-9ad3-1696c8168b7f.png"><img src="https://user-images.githubusercontent.com/14809884/80020188-3bba8480-849e-11ea-9ad3-1696c8168b7f.png" width=48%></a>  
_(Click to enlarge, use [Back] to return)._  
* _**TIP:**_ Do not have a variation with “Any” in an attribute with a markup because WooCommerce will choose the “Any” variation regardless of others that may exist. (So if XX-Large is 5% more, you cannot have one variation for “XX-Large” and another for “Any size” to cover the rest because WooCommerce assumes Any includes XX-Large.)

### 3. Use the `Set regular price` and `Set sale price` bulk edit functions as you normally would.  

<a target="_blank" href="https://user-images.githubusercontent.com/14809884/80019482-33157e80-849d-11ea-9a92-f3f8aea2dfe4.png"><img src="https://user-images.githubusercontent.com/14809884/80019482-33157e80-849d-11ea-9a92-f3f8aea2dfe4.png" width=48%></a>
<a target="_blank" href="https://user-images.githubusercontent.com/14809884/80020276-5987e980-849e-11ea-8fbd-39609a56a411.png"><img src="https://user-images.githubusercontent.com/14809884/80020276-5987e980-849e-11ea-8fbd-39609a56a411.png" width=48%></a>  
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
