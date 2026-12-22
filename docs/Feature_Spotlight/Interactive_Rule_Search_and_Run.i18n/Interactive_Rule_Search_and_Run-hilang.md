> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# इंटरएक्टिव नियम खोजें और चलाएँ

यह स्पॉटलाइट इंटरैक्टिव नियम-खोज और निष्पादन प्रणाली, वोकल कमांड, लाइव नेविगेशन और त्वरित निष्पादन को जोड़ने पर प्रकाश डालता है।

## मुख्य विशेषताएं
[1] **डुअल-पेन लाइव सर्च (`fzf`):** बायां फलक नियम फ़ाइलों को फ़िल्टर करता है; दायां फलक `preview_rule.py` के माध्यम से लाइन-संदर्भ पूर्वावलोकन प्रदर्शित करता है।
[2] **त्वरित निष्पादन (`Enter` / `Ctrl+R`):** पृष्ठभूमि में `run_palette_command.py` के माध्यम से निकाले गए लक्ष्य कमांड को तुरंत चलाता है।
[3] **डायरेक्ट एडिटिंग (`Ctrl+E`):** एडिटर (`@line` के साथ CudaText, `--line` के साथ केट/VS कोड) को सीधे लक्षित लाइन पर लॉन्च करता है।
[4] **फ़्लोटिंग विंडो हॉटकी:** तेज़, डेस्कटॉप-एकीकृत कार्यक्षेत्र वर्कफ़्लो के लिए `Super+S` से बंधा हुआ।
[5] **वॉयस-कमांड संचालित:** कई वॉयस कमांड तेज, लक्षित लुकअप के लिए `search_rules.sh` में खोज पैटर्न को पूर्व-कॉन्फ़िगर करते हैं।
[6] **ब्लूप्रिंट नियम निर्माण (`Ctrl+N`):** `config/maps/_privat/quick_rules/<app>/<lang>/` के तहत वर्तमान प्रॉम्प्ट से एक विंडो-स्कोप्ड `FUZZY_MAP_pre.py` ब्लूप्रिंट नियम (`__init__.py`, `_common_meta`, `only_in_windows` और `# EXAMPLE:` के साथ) बनाता है या जोड़ता है और इसे आपके संपादक में खोलता है।
[7] **संदर्भ-पिन किए गए नियम (`⭐[APP]`):** `run_rule.sh` में, 3 सक्रिय-विंडो `only_in_windows` नियम (हालिया निष्पादन इतिहास द्वारा प्राथमिकता वाले) को `⭐[APP]` के साथ चिह्नित किया जाता है और क्वेरी खाली होने पर शीर्ष पर पिन किया जाता है।

## क्रॉस-प्लेटफ़ॉर्म समर्थन
- **लिनक्स बाश (`run_rule.sh` / `search_rules.sh`):** इतिहास ट्रैकिंग और क्लिपबोर्ड संचालन (`Ctrl+X` / `Ctrl+A`) के साथ पूरी तरह से सुविधाओं वाला कार्यान्वयन।
- **विंडोज पावरशेल (`search_rules.ps1`):** सहायक उपकरण जो हल्का टर्मिनल खोज क्षमताएँ प्रदान करता है।

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




