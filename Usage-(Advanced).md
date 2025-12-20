# Advanced usage for Markup-by-Attribute

Note: These instructions assume you have already read the [basic Usage](usage/) instructions, and are familiar with Markup-by-Attribute's features.

### Table of Contents
* [Markup column on attribute terms](#markup-column-on-attribute-terms)
* [Changing the style of the markup](#changing-the-style-of-the-markup)
* [Putting the markup in the attribute name](#putting-the-markup-in-the-attribute-name)
  * [Tell Markup-by-Attribute to add the markup to the option name](#tell-markup-by-attribute-to-add-the-markup-to-the-option-name)
  * [Updating the option names](#updating-the-option-names)

## Markup column on attribute terms

When viewing attribute terms (**Products** → **Attributes** → click an attribute name), Markup-by-Attribute adds a **Markup** column that displays the markup value for each term.

[TODO: screenshot - markup-column.png]
_(Click to enlarge, use [Back] to return)._

The column is sortable—click the header to sort terms by their markup value. This makes it easy to see all terms that have markups assigned.

## Changing the style of the markup

Because the markup description is bracketed in `<span>` tags, CSS can be used to modify its appearance on the product page. Simply modify the ID “#mbainfo”.

Notice that after using the `Set regular prices` function, product variations affected by a markup will have something like the following in the description.
```
<span id="mbainfo">Product price $39.95
Add $2.00 for Blue
Subtract $1.00 for X-Small
</span>
```

We're going to change the descriptive text on the product page by adding the following to either the site's CSS or the `Additional CSS` in the `Customize` panel in the WordPress dashboard.  
```
#mbainfo {
   color: salmon;
}
```
The result will be salmon colored text on the product's page.  
<a target="_blank" href="images/css-salmon-text.png"><img src="images/css-salmon-text.png" width=45%></a>  
_(Click to enlarge, use [Back] to return)._  

## Putting the markup in the attribute name

You may want to use a theme or plugin that changes the way certain options are displayed. For instance, you may have a theme that allows you to change your color option to actual color samples. Markup-by-Attribute works with these themes, but you will lose the markup that appears next to the option in the option drop-down selector. The setting `Add markup to name?` allows you to still display the markup as long as your theme or plugin shows the name of the option when a cursor hovers over it.

### Tell Markup-by-Attribute to add the markup to the option name

The checkbox `Add Markup to Name?` is found near the bottom of the Add new attribute page. You can select it when creating a new attribute, if you know that you will need it.

<a target="_blank" href="images/add-markup-to-name-new.png"><img src="images/add-markup-to-name-new.png" width=45%></a>  
_(Click to enlarge, use [Back] to return)._  

Or, you can edit the attribute later and check it off if you discover it is necessary. Note that to edit an attribute, you must select [Edit] under the attribute name.

<a target="_blank" href="images/add-markup-to-name-edit1.png"><img src="images/add-markup-to-name-edit1.png" width=45%></a>
<a target="_blank" href="images/add-markup-to-name-edit2.png"><img src="images/add-markup-to-name-edit2.png" width=45%></a>  
_(Click to enlarge, use [Back] to return)._  

### Updating the option names ###

The options with markups will not automatically rename themselves. You must update them. If you are adding the markups for the first time, the markup will be added to the option name. However, if you have already added the markup, you must go back into the options and select [Update].

<a target="_blank" href="images/update-option.png"><img src="images/update-option.png" width=45%></a>  
_(Click to enlarge, use [Back] to return)._  

Now, provided your theme or plugin displays the option name when the cursor hovers over it, the markup will appear on the product page, even though the drop-box selector has been replaced.

<a target="_blank" href="images/color-swatches-hover1.png"><img src="images/color-swatches-hover1.png" width=45%></a>
<a target="_blank" href="images/color-swatches-hover2.png"><img src="images/color-swatches-hover2.png" width=45%></a>  
_(Click to enlarge, use [Back] to return)._  

_**Note:**_ Since this feature renames each option of an attribute, irrespective of the products that the attributes are used on, it cannot calculate the cost of the markup. For instance, assume that Blue is 2% more, which would be $0.60 for a $29.95 item. With this feature turned off, the drop-down box will read `Blue (+$0.60)`. But with this feature turned on, you will see `Blue (Add 2%)`.