Markup by Attribute's settings can be found on the `WooCommerce` => `Settings` page, `Products` tab.

![Image](https://ps.w.org/markup-by-attribute-for-woocommerce/assets/screenshot-7.png)

### Option Drop-down Behavior
Should Markup-by-Attribute add the markup to the options drop-down box, and should the currency symbol be displayed?
* Do NOT show the markup in the options drop-down box.
* Show the markup WITH the currency symbol in the options drop-down box.
* Show the markup WITHOUT the currency symbol in the options drop-down box. _(Default)_

The currency symbol may be viewed by some as cluttering the options drop-down box.  In fact, some may not want the markup to appear in the options drop-down at all.  This setting gives the option to include the currency symbol, 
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


### Description Behavior
How should Markup-by-Attribute handle adding price markup information to the variation description?
* Overwrite the variation description with price information.
* Add pricing information to the end of the existing description. _(Default)_
* Do not add pricing information to the description field.

Assume the description of a variation with a markup contains the following text before the prices are set.
```
Aenean ultricies mi vitae est. Mauris placerat eleifend leo.
```
If `Overwrite` is chosen, the description would look something like the following after the prices are set.
```
<span id="mbainfo">Product price $39.95
Add $5.00 for Logo
</span>
```
If `Add pricing information` is chosen, the description would look something like the following after the prices are set.
```
Aenean ultricies mi vitae est. Mauris placerat eleifend leo.
<span id="mbainfo">Product price $39.95
Add $5.00 for Logo
</span>
```
If `Do not add pricing information` is chosen, the description will remain untouched.
```
Aenean ultricies mi vitae est. Mauris placerat eleifend leo.
```

### Digits Below Decimal Point For Markups
Number of digits that appear after the decimal point in markups. Valid values are 0 through 6. _(Default: 2)_

This option affects both the options drop-down box and the variation description. If, for instance, it is set to 3, the options drop-down will appear to the customer something like this,
```
...
Medium
Large
X-Large (+1.123)
XX-Large (+3.456)
```
And the description will appear like this,
```
Product price $39.987
Add $5.432 for Logo
```

### Currency Symbol Before Markup
What currency symbol should appear before the markup? Leave blank for none. _(Default: $)_

If set to the Japanese Yen symbol, ¥, the customer will see the following,
```
Product price ¥1234
Add ¥1 for Logo
```
Symbol before and symbol after are not mutually exclusive.
### Currency Symbol After Markup
What currency symbol should appear after the markup? Leave blank for none. _(Default: none)_

If set to the Euro symbol, €, the customer will see the following,
```
Product price 34€
Add 2€ for Logo
```
Symbol before and symbol after are not mutually exclusive.

### Variation Max
Use Cautiously: WooCommerce limits the number of linked variations you can create at a time to 50 to prevent server overload. To create more, you can run 'Create variations from all attributes' again, but this creates variations out of order. If you will have more than 50 variations of a product AND the order in the admin console is important, then set this number higher. _(Default: 50)_