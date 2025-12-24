<details open>
<summary><strong>Home</strong></summary>

- [Markup by Attribute](Home#markup-by-attribute)
  - [Faster and Easier](Home#faster-and-easier)
  - [Adds 'Markups' to Attribute Terms](Home#adds-markups-to-attribute-terms)
  - [Features](Home#features)
  - [Screenshots](Home#screenshots)

</details>

<details>
<summary><strong>Installation</strong></summary>

- [Installation](1.0_Installation#installation)
  - [Manual Installation](1.0_Installation#manual-installation)
  - [Automated Installation (Recommended)](1.0_Installation#automated-installation-recommended)
  - [Git Clone](1.0_Installation#git-clone)

</details>

<details>
<summary><strong>Usage</strong></summary>

- [Using Markup by Attribute for WooCommerce](2.0_Usage#using-markup-by-attribute-for-woocommerce)
  - [Before You Begin](2.0_Usage#before-you-begin)
  - [Three Easy Steps](2.0_Usage#three-easy-steps)
  - [When Markups Change](2.0_Usage#when-markups-change)
- [Usage - Apply Markups](2.1_Usage---Apply-Markups#applying-markups-to-prices)
- [Usage - Reapply Markups](2.2_Usage---Reapply-Markups#reapplying-markups)
- [Usage - Advanced](2.3_Usage---Advanced#advanced-usage)

</details>

<details>
<summary><strong>Settings</strong></summary>

- [Settings](3.0_Settings#settings)
  - [Markup Display](3.0_Settings#markup-display)
  - [Markup Calculation](3.0_Settings#markup-calculation)
  - [Other](3.0_Settings#other)
- [Settings - Per Attribute](3.1_Settings---Per-Attribute#per-attribute-settings)

</details>

<details>
<summary><strong>Donate</strong></summary>

- [Hello](4.0_Donate#hello)
  - [Help Me Continue Support](4.0_Donate#help-me-continue-support)

</details>

<script>
(function() {
  var path = window.location.pathname;
  var details = document.querySelectorAll('details');

  details.forEach(function(d) { d.removeAttribute('open'); });

  if (path.includes('1.0_') || path.includes('1.1_')) {
    details[1].setAttribute('open', '');
  } else if (path.includes('2.0_') || path.includes('2.1_') || path.includes('2.2_') || path.includes('2.3_')) {
    details[2].setAttribute('open', '');
  } else if (path.includes('3.0_') || path.includes('3.1_')) {
    details[3].setAttribute('open', '');
  } else if (path.includes('4.0_')) {
    details[4].setAttribute('open', '');
  } else {
    details[0].setAttribute('open', '');
  }
})();
</script>
