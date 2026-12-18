# Fonts in GraFx Publisher

![CHILI publisher logo](/assets/CHILI_publisher_RGB.svg){.applogo}

GraFx Studio and GraFx Publisher handle fonts separately. Fonts uploaded to the GraFx Fonts application are available in GraFx Studio only. GraFx Publisher templates use the fonts of the GraFx Publisher application.

For information on how to work with fonts in GraFx Publisher, please see [CHILI publisher Fonts Documentation](https://chilipublishdocs.atlassian.net/wiki/spaces/CPDOC/pages/1413922/Fonts) for more information.

Any fonts needed for GraFx Publisher templates should be uploaded within the GraFx Publisher application.

``` mermaid
erDiagram
  GraFx-Studio ||--|| GraFx-Fonts : "|"
  GraFx-Publisher ||--|| GraFx-Publisher-Fonts : "|"
  GraFx-Fonts {
  	has fonts
  	has Families
  }  
  GraFx-Publisher-Fonts {
  	has fonts
  }  
```
