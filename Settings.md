Markup-by-Attribute's settings can be found on the `WooCommerce` → `Settings` page, `Products` tab.
![MbA_Settings](images/settings-page.png)

## Markup Display ##
### Option Drop-down Behavior
Should Markup-by-Attribute add the markup to the options drop-down box, and should the currency symbol be displayed?
* Do NOT show the markup in the options drop-down box.
* Show the markup WITH the currency symbol in the options drop-down box.
* Show the markup WITHOUT the currency symbol in the options drop-down box. _(Default)_

This setting gives the option to not include the markup at all,

> X-Small  
> Small  
> Medium  
> Large  
> X-Large  
> XX-Large  

Or display the markup with the currency symbol,

> X-Small (-$2.25)  
> Small  
> Medium  
> Large  
> X-Large (+$2.25)  
> XX-Large (+$4.50)  

Or without the currency symbol.

> X-Small (-2.25)  
> Small  
> Medium  
> Large  
> X-Large (+2.25)  
> XX-Large (+4.50)  

_Because the product options drop-down box is generated when the product page is loaded, changes to this setting take place immediately._

### Variation Description Behavior
How should Markup-by-Attribute handle adding price markup information to the variation description?
* Do not add pricing information to the description field.
* Add pricing information to the end of the existing description. _(Default)_
* Overwrite the variation description with price information.

Assume the description of a variation with a markup contains the following text before the prices are set.

> Aenean ultricies mi vitae est. Mauris placerat eleifend Leo.

If `Overwrite` is chosen, the description would look something like the following after the prices are set.

> <span id="mbainfo">Product price $39.95  
> Add $5.00 for Logo  
> </span>  

If `Add pricing information` is selected, the description would look something like the following after the prices are set.

> Aenean ultricies mi vitae est. Mauris placerat eleifend Leo.  
> <span id="mbainfo">Product price $39.95  
> Add $5.00 for Logo  
> </span>  

And, if `Do not add pricing information` is selected, the description will remain untouched.

> Aenean ultricies mi vitae est. Mauris placerat eleifend Leo.

_Since the variation description is changed when the regular price of a product is updated, this setting does not have effect until new regular prices are generated. Note that changing the sale price of a product will not update the description._

### Hide Base Price ###
Do NOT show the base price in the product description.

With this option OFF (the default), the variation description will look similar to this in your shop.

> Product price $44.95  
> Subtract $2.25 for X-Small  
> Add $5.00 for Logo  
> 
> $47.70  

With **Hide Base Price** set ON, the variation description will not include the product's base price.

> Subtract $2.25 for X-Small  
> Add $5.00 for Logo  
> 
> $47.70  

_This setting affects products individually and takes effect when you recalculate the regular price for the product. (Default: OFF)_

## Markup Calculation ##
### Sale Price Markup
Should Markup-by-Attribute calculate percentage markups on sale prices?

When Markup-by-Attribute calculates a percentage markup for a product, it uses the regular price regardless of the sale price, if there is one. For instance, assume you have a product that you have priced at $44.95 USD and extra-small is marked down by 5%. The product is on sale for $39.95 USD. But, since 5% of $44.95 is $2.25, the final sale price will be $37.70 USD.

> Product price $44.95  
> Subtract $2.25 for X-Small  
> 
> <strike>$42.70</strike>  **$37.70**  

But, you may want the markdown calculated on the sale price instead of the regular price. If you select the **Sale Price Markup** option, the 5% markdown above will be calculated on the $39.95 USD sale price, rather than the $44.95 USD regular price. The resulting markdown will be $2.00 instead of $2.25.

> Product price $44.95  
> Subtract $2.25 for X-Small  
> 
> <strike>$42.70</strike>  **$37.95**  

Notice that the variation description contains _regular price_ information. The $2.00 markdown is reflected _only_ in the sale price. Since the customer does not know how the markdown or sale price were calculated, this could become confusing for customers that try to reverse engineer the sale price.

Note, also, this setting has no effect on fixed price markups. For instance, If **Sale Price Markup** is selected and a $5.00 logo is added, the X-Small shirt above would result in a $47.70 USD regular price and a $42.95 USD final sale price.

> Product price $44.95  
> Subtract $2.25 for X-Small  
> Add $5.00 for Logo  
> 
> <strike>$47.70</strike>  **$42.95**  

_This setting affects products individually and takes effect when you recalculate the sale price for the product. (Default: OFF)_

### Round Markup
Some stores want prices with specific numbers below the decimal place (such as xx.00 or xx.95). Rounding percentage markups will keep the value below the decimal.

Assume it is essential to you that all prices end in '95'. You have a product that you have priced at $44.95 USD and extra-small is marked down by 5%.  Since 5% of $44.95 is $2.25, the final price will be $42.70 USD and you will lose the '95' at the end.

> Product price $44.95  
> Subtract $2.25 for X-Small  
> 
> $42.70 

With **Round Markup** set ON, $2.25 becomes $2.00.  When subtracted from $44.95, the final price is $42.95 USD. Therefore, the '95' after the decimal point is retained.

> Product price $44.95  
> Subtract $2.00 for X-Small  
> 
> $42.95 

_This setting affects products individually and takes effect when you recalculate the sale price for the product. (Default: OFF)_

## Other ##
### Show Attributes on Product List
Should Markup-by-Attribute include a column on the 'All Products' page to show all attributes associated with the products? When set on, you can filter by attribute, making it easier to find products that contain attributes you may have changed.

With this setting on, an additional column will appear in the All Products list. The names of the attributes associated with the product will appear in that column. Clicking on the attribute name will filter the list by that attribute, making it easy to find all products that have that attribute.
![Attributes column on](images/attributes-column-on.png)

With this setting off (the default), the additional column does not appear in the All Products list.
![Attributes column off](images/attributes-column-off.png)

You can also turn this setting on so it is available when needed, and control its appearance with the `Screen Options`.
![Screen Options](images/screen-options.png)

### Variation Max
Use Cautiously: WooCommerce limits the number of linked variations you can create at a time to 50 to prevent server overload. To create more, you can run 'Create variations from all attributes' again, but this creates variations out of order. If you have more than 50 variations of a product AND the order in the admin console is important, then set this number higher. _(Default: 50)_

### Base Price Display
Markup-by-Attribute tracks the base price (before markups) for variable products. This information appears in two places:

**All Products Page**
A "Base Price" column shows the base regular price (and sale price, if set) for each variable product.

[TODO: screenshot - base-price-column.png]

**Product General Tab**
When editing a variable product, the General tab shows read-only Base Price fields. These display the base regular and sale prices that markups are calculated from.

[TODO: screenshot - base-price-general-tab.png]

_**NOTE:** Base prices are set when you use the bulk price actions on the Variations tab. The fields on the General tab are read-only._

## Attribute-Level Settings ##

These settings are found on the attribute edit page (**Products** → **Attributes** → click an attribute name), not the main settings page. They apply to all terms within that attribute.

[TODO: screenshot - attribute-settings.png]

### Do Not Overwrite Theme
Some themes and plugins replace the standard options drop-down with enhanced selectors (like color swatches). If Markup-by-Attribute's dropdown modifications interfere with your theme's display, enable this option to prevent the plugin from modifying the dropdown.

_When enabled, markup values won't appear in the dropdown selector. Consider using "Add Markup to Name" or "Add Markup to Description" instead._

### Add Markup to Description
When enabled, the markup value is added to each term's description field. This is useful when your theme or plugin displays term descriptions (for example, in a tooltip when hovering over color swatches).

_This option modifies the actual term description, so it persists even if you deactivate the plugin._