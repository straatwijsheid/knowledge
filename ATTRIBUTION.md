# Attribution

This repository is licensed under CC-BY 4.0 (`LICENSE`). Please credit it as

> Straatwijsheid contributors, *Straatwijsheid knowledge* (https://github.com/straatwijsheid/knowledge), CC-BY 4.0.

Entries here are judgements about what streets are named after. They refer to data from other sources that keep their own terms:
OpenStreetMap (© OpenStreetMap contributors, ODbL) for street names and etymology tags, Wikidata (CC0) for items, labels and descriptions, CBS/PDOK (CC-BY 4.0) for
boundaries. 
Rotterdam entries with `"source": "gemeente_data"` are taken from Gemeente Rotterdam's *Straatnamen dataset openbaar*
(https://rotterdam.maps.arcgis.com/apps/instant/basic/index.html?appid=1adc2c33f8ad42b78073c7ec3e81b8cb), CC-BY 4.0: the names, years and roles are summarised
and translated from its descriptions, and some were corrected against it. Their Dutch text (`entity_description.nl`) is our short rendering of the
same facts and uses the dataset's own Dutch wording for roles and terms in places. `buurt_themes.json` for Rotterdam holds its
buurt themes (wijkthema's) as published there (`theme_nl`) and our English translation of them (`theme`). Credit Gemeente Rotterdam when you reuse them.

Amsterdam entries with `"source": "gemeente_data"` name their namesake after Gemeente Amsterdam's street register (BAG, *openbare ruimtes*,
https://api.data.amsterdam.nl/v1/bag/openbareruimtes/); the Dutch description is the register's own wording (shortened to its first sentences, with a plainly wrong year corrected) and the English one is our translation of it. Each entry's
`source_url` is the register record it came from. Licence, checked 1 January 2027: the national open data catalogue lists Amsterdam's BAG data, including
the description of the *openbare ruimte*, as CC0 1.0 (https://data.overheid.nl, dataset "Basisregistratie adressen en gebouwen (BAG)" of Gemeente
Amsterdam, id `d2f986f1-05a1-4b24-994d-42d746a9ae40`). That record is from 2022 and describes the older API; the current API documentation names no
licence and calls the data public. CC0 does not require credit; we give it, and ask you to credit Gemeente Amsterdam when you reuse these entries.

Leeuwarden entries with `"source": "gemeente_data"` are taken from Gemeente Leeuwarden's street name register
(https://www.leeuwarden.nl/wp-content/uploads/2025/07/Straatnamenregister.pdf, updated to 15 June 2025). The description in the register's language
(`source_lang`: Frisian or Dutch) is our short rendering of its explanation and uses the register's wording in places; the other languages are our
translations. No licence or reuse statement was found on the register or on the gemeente's disclaimer page (checked 1 January 2027), and the gemeente
has not been asked. Credit Gemeente Leeuwarden when you reuse these entries.

The Hague ('s-Gravenhage) entries with `"source": "gemeente_data"` name their namesake after the Haags Gemeentearchief's street name database
(*Haags straatnamenoverzicht*, https://haagsgemeentearchief.nl/bronnen-en-collecties/haags-straatnamenoverzicht). The Dutch description is the database's
own wording, shortened, with some plainly wrong life years corrected; the English one is our translation of it. Each entry's `source_url` is the record
it came from. Licence basis, checked 1 January 2027: the database is not one of the archive's downloadable open datasets and no licence is named for it.
We rely on the archive's open data page (https://haagsgemeentearchief.nl/over-ons/open-data), which describes open data as "gegevens zonder rechten of
beperkingen" and counts among it other data listed in its source overview. That is our reading; the archive has not been asked. Credit Haags
Gemeentearchief when you reuse these entries.

Contributors agree that their pull requests are released under CC-BY 4.0.
