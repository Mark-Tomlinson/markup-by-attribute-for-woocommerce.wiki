Markup by Attribute's settings can be found on the `WooCommerce` => `Settings` page, `Products` tab.

![Image](https://ps.w.org/markup-by-attribute-for-woocommerce/assets/screenshot-7.png)

### Option Drop-down Behavior
Should Markup-by-Attribute add the markup to the options drop-down box, and should the currency symbol be displayed?
* Do NOT show the markup in the options drop-down box.
* Show the markup WITH the currency symbol in the options drop-down box.
* Show the markup WITHOUT the currency symbol in the options drop-down box. _(Default)_

The currency symbol may be viewed by some as cluttering the options drop-down box.  In fact, some may not want the markup to appear in the options drop-down at all.  This setting gives the option to include the markup or not, and to include the currency symbol or not.
```
...
Medium
Large
X-Large (+$1.23)
XX-Large (+$3.45)
```
Or not include the currency symbol,
```
...
Medium
Large
X-Large (+1.23)
XX-Large (+3.45)
```
Or not include the markup at all,
```
...
Medium
Large
X-Large
XX-Large
```
Because the product options drop-down box is generated when the product page is loaded, changes to this setting take place immediately.

### Description Behavior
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
Since the variation description is changed when the regular price of a product is updated, this setting does not have effect until new regular prices are generated. Note that changing the sale price of a variation will not update the description.

### Variation Max
Use Cautiously: WooCommerce limits the number of linked variations you can create at a time to 50 to prevent server overload. To create more, you can run 'Create variations from all attributes' again, but this creates variations out of order. If you will have more than 50 variations of a product AND the order in the admin console is important, then set this number higher. _(Default: 50)_