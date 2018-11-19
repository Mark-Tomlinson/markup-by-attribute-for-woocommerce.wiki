Markup by Attribute's settings can be found on the `WooCommerce` => `Settings` page, `Products` tab.
![Markup-by-Attribute's Settings](https://ps.w.org/markup-by-attribute-for-woocommerce/assets/screenshot-7.png)
## Option Drop-down Behavior
Should Markup-by-Attribute add the markup to the options drop-down box, and should the currency symbol be displayed?
* Do NOT show the markup in the options drop-down box.
* Show the markup WITH the currency symbol in the options drop-down box.
* Show the markup WITHOUT the currency symbol in the options drop-down box. _(Default)_

This setting gives the option to not include the markup at all,
```
...
Medium
Large
X-Large
XX-Large
```
Or display the markup with the currency symbol,
```
...
Medium
Large
X-Large (+$1.23)
XX-Large (+$3.45)
```
Or without the currency symbol.
```
...
Medium
Large
X-Large (+1.23)
XX-Large (+3.45)
```
Because the product options drop-down box is generated when the product page is loaded, changes to this setting take place immediately.

## Description Behavior
How should Markup-by-Attribute handle adding price markup information to the variation description?
* Do not add pricing information to the description field.
* Add pricing information to the end of the existing description. _(Default)_
* Overwrite the variation description with price information.

Assume the description of a variation with a markup contains the following text before the prices are set.
```
Aenean ultricies mi vitae est. Mauris placerat eleifend Leo.
```
If `Overwrite` is chosen, the description would look something like the following after the prices are set.
```
<span id="mbainfo">Product price $39.95
Add $5.00 for Logo
</span>
```
If `Add pricing information` is chosen, the description would look something like the following after the prices are set.
```
Aenean ultricies mi vitae est. Mauris placerat eleifend Leo.
<span id="mbainfo">Product price $39.95
Add $5.00 for Logo
</span>
```
If `Do not add pricing information` is chosen, the description will remain untouched.
```
Aenean ultricies mi vitae est. Mauris placerat eleifend Leo.
```
Since the variation description is changed when the regular price of a product is updated, this setting does not have effect until new regular prices are generated. Note that changing the sale price of a product will not update the description.

## Round Markup
Some stores want prices with specific numbers below the decimal place (such as xx.00 or xx.95). Rounding percentage markups will keep the value below the decimal.

You've probably noticed that large retailers like to use x.95 or x.99 at the end of their prices.
```
Product price $44.95
Subtract $2.00 for X-Small
Add $5.00 for Logo

$47.95
```
But,
```
Product price $44.95
Subtract $2.25 for X-Small
Add $5.00 for Logo

$47.70 $42.70
```

## Variation Max
Use Cautiously: WooCommerce limits the number of linked variations you can create at a time to 50 to prevent server overload. To create more, you can run 'Create variations from all attributes' again, but this creates variations out of order. If you will have more than 50 variations of a product AND the order in the admin console is important, then set this number higher. _(Default: 50)_