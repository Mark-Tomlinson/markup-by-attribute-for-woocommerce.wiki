Markup by Attribute's settings can be found on the `WooCommerce` => `Settings` page, `Products` tab.
![Markup-by-Attribute's Settings](https://ps.w.org/markup-by-attribute-for-woocommerce/assets/screenshot-7.png)
## Markup Display
### Option Drop-down Behavior
Should Markup-by-Attribute add the markup to the options drop-down box, and should the currency symbol be displayed?
* Do NOT show the markup in the options drop-down box.
* Show the markup WITH the currency symbol in the options drop-down box.
* Show the markup WITHOUT the currency symbol in the options drop-down box. _(Default)_

This setting gives the option to not include the markup at all,

> Medium  
> Large  
> X-Large  
> XX-Large  

Or display the markup with the currency symbol,

> Medium  
> Large  
> X-Large (+$1.23)  
> XX-Large (+$3.45)  

Or without the currency symbol.

> Medium  
> Large  
> X-Large (+1.23)  
> XX-Large (+3.45)  

Because the product options drop-down box is generated when the product page is loaded, changes to this setting take place immediately.

### Include the Increase (Decrease) in the Term Name
Rewrite the names of the attribute terms to include the increase or decrease. This allows compatibility with plugins that replace the options drop-down box. Uses the drop-down list behavior settings (see above).

With this option off  
<table>
  <tr>
    <th>Name</th>
    <th>Blue</th>
  </tr>
  <tr>
    <th>Slug</th>
    <th>blue</th>
  </tr>
  <tr>
    <th>Description</th>
    <th>(Markup +2.5%)</th>
  </tr>
  <tr>
    <th>Markup (or markdown)</th>
    <th>+2.5%</th>
  </tr>
</table>
| Name | Blue |  
| Slug | blue |  
| Description | (Markup: +2%) |  
| Markup (or markdown) | +2% |  

With this setting turned on
> Name                  Blue (+2%)  
> Slug                  blue  
> Description           (Markup: +2%)  
> Markup (or markdown)  +2%  

_Note: Percentage markups will be displayed only as a percentage._

_Note: If this option is used and later turned off, you will have to update the attribute terms to remove the markup from the name. This can be accomplished by selecting the term for edit and then clicking the [Update] button without changing anything else._

Because this setting affects the attribute term names individually, changes do not take place until the term is edited and saved.

### Description Behavior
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

If `Add pricing information` is chosen, the description would look something like the following after the prices are set.

> Aenean ultricies mi vitae est. Mauris placerat eleifend Leo.  
> <span id="mbainfo">Product price $39.95  
> Add $5.00 for Logo  
> </span>  

If `Do not add pricing information` is chosen, the description will remain untouched.

> Aenean ultricies mi vitae est. Mauris placerat eleifend Leo.

Since the variation description is changed when the regular price of a product is updated, this setting does not have effect until new regular prices are generated. Note that changing the sale price of a product will not update the description.

## Markup Calculation
### Use Sale Price for Markup
Price adjustments are calculated based on the normal price of the product, even if the sales price is present. This option tells Markup-by-Attribute to use the sale price for percentage markups.

_Keep in mind that regular price adjustments will always be displayed in the Attribute drop-down menu and in the product description regardless of this setting._

In the example below, the regular price is $44.95, but the product is on sale for $39.95. Extra-extra-large adds 10% to the price, or $4.50 when calculated against the regular price of $44.95. The default behavior of **Use Sale Price for Markup** is to use the regular price to calculate the markup, so the sale price is $39.95 + $4.50 = $44.45.

> Size  
>> XX-Large (+4.50)
> 
> Product price $44.95  
> Add $4.50 for XX-Large
> 
> ~~$49.45~~ $44.45

In the same example, if we check the **Use Sale Price for Markup** box, Markup by Attribute will use the sale price to calculate the markup, so the final price is $39.95 + $4.00 = $43.95.

> Size  
>> XX-Large (+4.50)
> 
> Product price $44.95  
> Add $4.50 for XX-Large
> 
> ~~$49.45~~ $43.95

Notice that the drop-down box and description remain with $4.50 in them. This is necessary so that sales can be turned off without having to recalculate the markup and rewriting the descriptions.

This setting does not take effect until new sale prices are generated.

### Round Markup
Some stores want prices with specific numbers below the decimal place (such as xx.00 or xx.95). Rounding percentage markups will keep the value below the decimal.

Assume it is important to you that all prices end in '95'. You have a product that you have priced at $44.95 USD and extra-small is marked down by 5%.  Since 5% of $44.95 is $2.25, the final price will be $42.70 USD and you will lose the '95' at the end.

> Product price $44.95  
> Subtract $2.25 for X-Small  
> 
> $42.70 

With **Round Markup** set on, $2.25 becomes $2.00.  When subtracted from $44.95, the final price is $42.95 USD. Therefore, the '95' after the decimal point is retained.

> Product price $44.95  
> Subtract $2.00 for X-Small  
> 
> $42.95 

## Other
### Variation Max
Use Cautiously: WooCommerce limits the number of linked variations you can create at a time to 50 to prevent server overload. To create more, you can run 'Create variations from all attributes' again, but this creates variations out of order. If you will have more than 50 variations of a product AND the order in the admin console is important, then set this number higher. _(Default: 50)_