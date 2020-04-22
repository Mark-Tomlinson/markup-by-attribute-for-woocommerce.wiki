# Advanced usage for Markup by Attribute  

Note: These instructions assume you have already read the [basic Usage](usage/) instructions, and are familiar with Markup by Attribute's features.

## Changing the style of the markup

Because the markup description is bracketed in `<span>` tags, CSS can be used to modify its appearance on the product page. Simply modify the id “#mbainfo”.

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
<a target="_blank" href="https://user-images.githubusercontent.com/14809884/80030571-028a1080-84ae-11ea-8603-60f1c8d7518b.png"><img src="https://user-images.githubusercontent.com/14809884/80030571-028a1080-84ae-11ea-8603-60f1c8d7518b.png" width=48%></a>  
_(Click to enlarge, use [Back] to return)._  

<a target="_blank" href="https://user-images.githubusercontent.com/14809884/80022112-3448aa80-84a1-11ea-8920-acfcb2aa2810.png"><img src="https://user-images.githubusercontent.com/14809884/80022112-3448aa80-84a1-11ea-8920-acfcb2aa2810.png" width=48%></a>
<a target="_blank" href="https://user-images.githubusercontent.com/14809884/80022655-00ba5000-84a2-11ea-9ff2-e44a462276e1.png"><img src="https://user-images.githubusercontent.com/14809884/80022655-00ba5000-84a2-11ea-9ff2-e44a462276e1.png" width=48%></a>  
_(Click to enlarge, use [Back] to return)._  
