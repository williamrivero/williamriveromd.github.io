# City-center update report

Input and output: 1,012 clinics. Input municipality rows: 208 across 130 PSGC codes. Applied corrections first; 206 remaining municipality rows across 130 areas were candidates. Relocated 204 rows in 129 areas.

## Counts by precision

| Precision | Rows |
|---|---:|
| barangay | 655 |
| building | 27 |
| city_center | 204 |
| facility | 24 |
| municipality | 2 |
| street | 100 |

## Relocated cities and municipalities

Coordinates are latitude, longitude. One line per distinct original point within each PSGC area. Distances use the existing great-circle helper.

| City / municipality | Province / city | PSGC | Clinic rows | Old point | New point | Moved km | Source |
|---|---|---|---:|---|---|---:|---|
| Baguio | BAGUIO CITY | 1430300000 | 2 | 16.399427, 120.593797 | 16.413834, 120.591408 | 1.622 | city hall |
| Bontoc | MOUNTAIN PROVINCE | 1404404000 | 1 | 17.137491, 120.966533 | 17.086337, 120.976840 | 5.793 | city hall |
| Paracelis | MOUNTAIN PROVINCE | 1404406000 | 1 | 17.140575, 121.463583 | 17.181270, 121.403595 | 7.816 | city hall |
| Sabangan | MOUNTAIN PROVINCE | 1404407000 | 1 | 16.938512, 120.924913 | 17.005667, 120.922306 | 7.472 | city hall |
| San Nicolas | ILOCOS NORTE | 0102820000 | 1 | 18.147261, 120.592276 | 18.172960, 120.593785 | 2.862 | city hall |
| Laoag | ILOCOS NORTE | 0102812000 | 1 | 18.198034, 120.591987 | 18.195021, 120.591763 | 0.336 | city hall |
| Rosario | LA UNION | 0103313000 | 1 | 16.253162, 120.464179 | 16.229758, 120.486911 | 3.558 | city hall |
| Tubao | LA UNION | 0103320000 | 1 | 16.338102, 120.427007 | 16.346194, 120.413437 | 1.705 | city hall |
| Pugo | LA UNION | 0103312000 | 1 | 16.309258, 120.476626 | 16.320437, 120.467879 | 1.555 | city hall |
| Malasiqui | PANGASINAN | 0105524000 | 1 | 15.906215, 120.457085 | 15.920281, 120.412837 | 4.983 | city hall |
| San Carlos | PANGASINAN | 0105532000 | 1 | 15.902873, 120.331574 | 15.924816, 120.347307 | 2.964 | city hall |
| Tuguegarao City | CAGAYAN | 0201529000 | 1 | 17.607192, 121.730921 | 17.650527, 121.753814 | 5.395 | city hall |
| San Mateo | ISABELA | 0203132000 | 1 | 16.885003, 121.603267 | 16.882052, 121.584807 | 1.991 | city hall |
| Angeles | ANGELES CITY | 0330100000 | 3 | 15.166832, 120.545245 | 15.165536, 120.608022 | 6.739 | city hall |
| Bustos | BULACAN | 0301406000 | 2 | 14.929805, 120.923640 | 14.953689, 120.918886 | 2.704 | city hall |
| Guiguinto | BULACAN | 0301408000 | 1 | 14.842326, 120.878527 | 14.827492, 120.878929 | 1.650 | city hall |
| Plaridel | BULACAN | 0301417000 | 2 | 14.891877, 120.830482 | 14.886879, 120.859980 | 3.218 | city hall |
| Santa Maria | BULACAN | 0301423000 | 1 | 14.835754, 120.988775 | 14.819334, 120.960421 | 3.553 | city hall |
| Malolos | BULACAN | 0301410000 | 1 | 14.832010, 120.831864 | 14.860880, 120.810174 | 3.967 | city hall |
| Pandi | BULACAN | 0301415000 | 1 | 14.876469, 120.938201 | 14.865538, 120.958285 | 2.477 | city hall |
| Calumpit | BULACAN | 0301407000 | 1 | 14.903671, 120.766023 | 14.913965, 120.764752 | 1.153 | city hall |
| Norzagaray | BULACAN | 0301413000 | 1 | 14.883204, 121.181902 | 14.904966, 121.042328 | 15.192 | city hall |
| Pulilan | BULACAN | 0301418000 | 1 | 14.923368, 120.828411 | 14.901304, 120.849062 | 3.308 | city hall |
| Guimba | NUEVA ECIJA | 0304911000 | 1 | 15.642098, 120.749300 | 15.660457, 120.766944 | 2.781 | city hall |
| Rizal | NUEVA ECIJA | 0304923000 | 1 | 15.680504, 121.106507 | 15.708003, 121.101909 | 3.097 | city hall |
| Cabanatuan | NUEVA ECIJA | 0304903000 | 1 | 15.498962, 121.001113 | 15.470805, 120.951948 | 6.129 | city hall |
| Santo Tomas | PAMPANGA | 0305421000 | 1 | 15.010713, 120.714374 | 14.996743, 120.704187 | 1.900 | city hall |
| Guagua | PAMPANGA | 0305407000 | 1 | 14.982682, 120.613456 | 14.965036, 120.633606 | 2.921 | city hall |
| Mabalacat City | PAMPANGA | 0305409000 | 1 | 15.218161, 120.522543 | 15.244121, 120.564438 | 5.342 | city hall |
| San Fernando | PAMPANGA | 0305416000 | 3 | 15.063787, 120.658862 | 15.027785, 120.693912 | 5.495 | city hall |
| Tarlac | TARLAC | 0306916000 | 1 | 15.488163, 120.610368 | 15.486869, 120.589865 | 2.202 | city hall |
| Paniqui | TARLAC | 0306910000 | 2 | 15.664088, 120.539535 | 15.667875, 120.577664 | 4.104 | city hall |
| Masinloc | ZAMBALES | 0307106000 | 1 | 15.536651, 120.074057 | 15.532811, 119.957921 | 12.449 | city hall |
| Caloocan | CALOOCAN CITY | 1380100000 | 4 | 14.749189, 121.043442 | 14.648854, 120.990608 | 12.521 | city hall |
| Manila | CITY OF MANILA | 1380600000 | 3 | 14.615694, 120.967898 | 14.589296, 120.981641 | 3.287 | city hall |
| Manila | CITY OF MANILA | 1380600000 | 1 | 14.585326, 120.994373 | 14.589296, 120.981641 | 1.439 | city hall |
| Manila | CITY OF MANILA | 1380600000 | 3 | 14.617622, 120.983848 | 14.589296, 120.981641 | 3.159 | city hall |
| Manila | CITY OF MANILA | 1380600000 | 1 | 14.595815, 120.993908 | 14.589296, 120.981641 | 1.506 | city hall |
| Manila | CITY OF MANILA | 1380600000 | 1 | 14.584756, 120.984206 | 14.589296, 120.981641 | 0.575 | city hall |
| Manila | CITY OF MANILA | 1380600000 | 1 | 14.599124, 120.984441 | 14.589296, 120.981641 | 1.134 | city hall |
| Manila | CITY OF MANILA | 1380600000 | 1 | 14.588351, 120.968660 | 14.589296, 120.981641 | 1.401 | city hall |
| Las Piñas | LAS PIÑAS CITY | 1380200000 | 2 | 14.431676, 121.003738 | 14.449699, 120.982604 | 3.032 | city hall |
| Makati | MAKATI CITY | 1380300000 | 3 | 14.557042, 121.032926 | 14.570486, 121.027218 | 1.616 | city hall |
| Malabon | MALABON CITY | 1380400000 | 1 | 14.673327, 120.960227 | 14.657705, 120.950940 | 2.004 | city hall |
| Mandaluyong | MANDALUYONG CITY | 1380500000 | 1 | 14.585820, 121.040104 | 14.577704, 121.033656 | 1.138 | city hall |
| Marikina | MARIKINA CITY | 1380700000 | 1 | 14.648650, 121.107621 | 14.633031, 121.098945 | 1.972 | city hall |
| Parañaque | PARAÑAQUE CITY | 1381000000 | 4 | 14.485066, 121.016777 | 14.470542, 121.022305 | 1.721 | city hall |
| Pasay City | PASAY CITY | 1381100000 | 2 | 14.531959, 120.987455 | 14.543881, 120.994481 | 1.526 | city hall |
| Pasig | PASIG CITY | 1381200000 | 1 | 14.584642, 121.084313 | 14.559818, 121.081571 | 2.776 | city hall |
| Quezon City | QUEZON CITY | 1381300000 | 8 | 14.682771, 121.064366 | 14.646377, 121.050007 | 4.332 | city hall |
| Taguig | TAGUIG CITY | 1381500000 | 1 | 14.507747, 121.060622 | 14.528940, 121.069927 | 2.561 | city hall |
| Rodriguez | PROVINCE OF RIZAL | 0405808000 | 1 | 14.761694, 121.185904 | 14.732449, 121.145478 | 5.429 | city hall |
| Taytay | PROVINCE OF RIZAL | 0405813000 | 2 | 14.557934, 121.139137 | 14.552467, 121.130614 | 1.100 | city hall |
| Binangonan | PROVINCE OF RIZAL | 0405804000 | 1 | 14.479513, 121.202655 | 14.481763, 121.188173 | 1.579 | city hall |
| Cainta | PROVINCE OF RIZAL | 0405805000 | 1 | 14.591970, 121.129965 | 14.580189, 121.114654 | 2.105 | city hall |
| Rosario | CAVITE | 0402117000 | 1 | 14.418309, 120.863211 | 14.416199, 120.855625 | 0.850 | city hall |
| Alfonso | CAVITE | 0402101000 | 1 | 14.127275, 120.839786 | 14.137914, 120.855162 | 2.037 | city hall |
| Dasmariñas | CAVITE | 0402106000 | 3 | 14.305934, 120.965386 | 14.326598, 120.936394 | 3.878 | city hall |
| General Trias | CAVITE | 0402108000 | 3 | 14.320092, 120.898412 | 14.386250, 120.880940 | 7.593 | city hall |
| Imus | CAVITE | 0402109000 | 3 | 14.400181, 120.934092 | 14.428574, 120.935909 | 3.163 | city hall |
| Kawit | CAVITE | 0402111000 | 1 | 14.438593, 120.899560 | 14.431802, 120.895082 | 0.896 | city hall |
| Bacoor | CAVITE | 0402103000 | 1 | 14.413064, 120.974785 | 14.430097, 120.964820 | 2.177 | city hall |
| Tanza | CAVITE | 0402120000 | 2 | 14.346715, 120.825717 | 14.392841, 120.854792 | 6.010 | city hall |
| Amadeo | CAVITE | 0402102000 | 1 | 14.176536, 120.930858 | 14.170213, 120.922160 | 1.172 | city hall |
| Indang | CAVITE | 0402110000 | 1 | 14.183149, 120.870562 | 14.202799, 120.875310 | 2.244 | city hall |
| Gen. Mariano Alvarez | CAVITE | 0402123000 | 2 | 14.309246, 121.013057 | 14.295665, 121.006800 | 1.654 | city hall |
| Biñan | LAGUNA | 0403403000 | 1 | 14.306953, 121.075041 | 14.314980, 121.079776 | 1.028 | city hall |
| Nagcarlan | LAGUNA | 0403417000 | 1 | 14.127642, 121.409536 | 14.133256, 121.415075 | 0.864 | city hall |
| Lucena | LUCENA CITY | 0431200000 | 3 | 13.940360, 121.611059 | 13.960815, 121.633668 | 3.336 | city hall |
| Tayabas | QUEZON | 0405647000 | 1 | 14.024728, 121.595348 | 14.015413, 121.586805 | 1.386 | city hall |
| Infanta | QUEZON | 0405620000 | 1 | 14.660275, 121.534926 | 14.736892, 121.641211 | 14.257 | city hall |
| San Juan | BATANGAS | 0401023000 | 1 | 13.761972, 121.380293 | 13.792379, 121.405573 | 4.346 | city hall |
| Ibaan | BATANGAS | 0401010000 | 1 | 13.817185, 121.136388 | 13.818388, 121.132073 | 0.485 | city hall |
| Alitagtag | BATANGAS | 0401002000 | 1 | 13.868620, 121.014233 | 13.866256, 121.005905 | 0.937 | city hall |
| Batangas City | BATANGAS | 0401005000 | 1 | 13.729315, 121.117993 | 13.755742, 121.058030 | 7.112 | city hall |
| Rosario | BATANGAS | 0401021000 | 1 | 13.784186, 121.291206 | 13.845678, 121.206271 | 11.440 | city hall |
| Laurel | BATANGAS | 0401011000 | 1 | 14.051575, 120.896100 | 14.050429, 120.932910 | 3.973 | city hall |
| Lipa | BATANGAS | 0401014000 | 1 | 13.945618, 121.179828 | 13.957228, 121.164622 | 2.088 | city hall |
| Balayan | BATANGAS | 0401003000 | 1 | 13.980163, 120.752085 | 13.938717, 120.728945 | 5.242 | city hall |
| Bauan | BATANGAS | 0401006000 | 1 | 13.804728, 120.956490 | 13.793781, 121.007132 | 5.602 | city hall |
| Mabini | BATANGAS | 0401016000 | 1 | 13.727927, 120.907508 | 13.748171, 120.941996 | 4.352 | city hall |
| Santo Tomas | BATANGAS | 0401028000 | 1 | 14.062558, 121.188274 | 14.110721, 121.142351 | 7.295 | city hall |
| Nasugbu | BATANGAS | 0401019000 | 1 | 14.133992, 120.651256 | 14.074288, 120.632486 | 6.941 | city hall |
| Mamburao | OCCIDENTAL MINDORO | 1705106000 | 1 | 13.231519, 120.648028 | 13.226470, 120.594703 | 5.799 | city hall |
| Puerto Galera | ORIENTAL MINDORO | 1705211000 | 1 | 13.466349, 120.938250 | 13.501199, 120.955163 | 4.285 | city hall |
| Legazpi | ALBAY | 0500506000 | 5 | 13.119685, 123.750193 | 13.138121, 123.734582 | 2.657 | city hall |
| Naga | NAGA CITY | 0501724000 | 2 | 13.638879, 123.241048 | 13.626072, 123.198680 | 4.795 | city hall |
| Sorsogon | SORSOGON | 0506216000 | 1 | 13.024176, 123.971904 | 12.980029, 124.024201 | 7.497 | city hall |
| Bacolod | BACOLOD CITY | 1830200000 | 1 | 10.650609, 123.014525 | 10.658863, 122.966432 | 5.335 | city hall |
| Roxas | CAPIZ | 0601914000 | 1 | 11.546165, 122.728622 | 11.583623, 122.752706 | 4.923 | city hall |
| Passi | ILOILO PROVINCE | 0603035000 | 3 | 11.156543, 122.664899 | 11.104918, 122.641215 | 6.295 | city hall |
| Iloilo | ILOILO CITY | 0631000000 | 6 | 10.730946, 122.557369 | 10.693357, 122.573235 | 4.525 | city hall |
| Bago | NEGROS OCCIDENTAL | 1804502000 | 1 | 10.505358, 122.959889 | 10.538246, 122.835179 | 14.116 | city hall |
| Tagbilaran | BOHOL | 0701242000 | 2 | 9.662880, 123.866113 | 9.653878, 123.866048 | 1.001 | city hall |
| San Miguel | BOHOL | 0701238000 | 1 | 9.975642, 124.322051 | 9.986322, 124.338570 | 2.164 | town place node |
| Danao City | CEBU PROVINCE | 0702223000 | 1 | 10.539603, 123.953035 | 10.519291, 124.027469 | 8.445 | city hall |
| Talisay | CEBU PROVINCE | 0702250000 | 1 | 10.285820, 123.816620 | 10.253412, 123.829326 | 3.862 | city hall |
| Carcar | CEBU PROVINCE | 0702214000 | 2 | 10.130135, 123.634090 | 10.106158, 123.647859 | 3.063 | city hall |
| Dalaguete | CEBU PROVINCE | 0702222000 | 1 | 9.808285, 123.490563 | 9.761901, 123.533041 | 6.947 | city hall |
| Moalboal | CEBU PROVINCE | 0702233000 | 1 | 9.947570, 123.424249 | 9.936795, 123.391983 | 3.732 | city hall |
| Toledo | CEBU PROVINCE | 0702251000 | 1 | 10.362951, 123.692409 | 10.379923, 123.658506 | 4.161 | city hall |
| Minglanilla | CEBU PROVINCE | 0702232000 | 1 | 10.278108, 123.780310 | 10.246034, 123.795604 | 3.940 | city hall |
| Dumanjug | CEBU PROVINCE | 0702224000 | 1 | 10.045424, 123.470273 | 10.057108, 123.435886 | 3.983 | city hall |
| Cebu | CEBU CITY | 0730600000 | 3 | 10.376301, 123.847727 | 10.292867, 123.901672 | 10.995 | city hall |
| Lapu-Lapu | LAPU-LAPU CITY | 0731100000 | 2 | 10.293948, 123.973973 | 10.316461, 123.965228 | 2.680 | city hall |
| Dumaguete | NEGROS ORIENTAL | 1804610000 | 1 | 9.300779, 123.284759 | 9.304989, 123.309544 | 2.760 | city hall |
| Bais | NEGROS ORIENTAL | 1804604000 | 1 | 9.615571, 123.070610 | 9.591819, 123.122185 | 6.241 | city hall |
| Baybay | LEYTE | 0803708000 | 1 | 10.711077, 124.838069 | 10.672073, 124.814831 | 5.026 | city hall |
| Palompon | LEYTE | 0803740000 | 1 | 11.022753, 124.443718 | 11.048079, 124.382225 | 7.278 | city hall |
| Catbalogan | WESTERN SAMAR | 0806005000 | 1 | 11.828761, 124.885332 | 11.775483, 124.883630 | 5.927 | city hall |
| Zamboanga | ZAMBOANGA CITY | 0931700000 | 1 | 7.201720, 122.183353 | 6.903906, 122.076477 | 35.153 | city hall |
| Pagadian | ZAMBOANGA DEL SUR | 0907322000 | 1 | 7.874883, 123.369039 | 7.827053, 123.435437 | 9.043 | city hall |
| Valencia | BUKIDNON | 1001321000 | 1 | 7.914042, 125.056317 | 7.902923, 125.089326 | 3.840 | city hall |
| Dangcagan | BUKIDNON | 1001303000 | 1 | 7.586802, 125.016746 | 7.611460, 125.001701 | 3.204 | city hall |
| Don Carlos | BUKIDNON | 1001304000 | 1 | 7.692690, 124.933949 | 7.680898, 124.995056 | 6.860 | city hall |
| Cagayan De Oro | CAGAYAN DE ORO CITY | 1030500000 | 4 | 8.340085, 124.530661 | 8.476948, 124.641167 | 19.477 | city hall |
| Mambajao | CAMIGUIN | 1001804000 | 1 | 9.217370, 124.702702 | 9.244731, 124.726770 | 4.029 | city hall |
| Linamon | LANAO DEL NORTE | 1003510000 | 1 | 8.165363, 124.155300 | 8.183252, 124.163428 | 2.181 | city hall |
| Ozamiz | MISAMIS OCCIDENTAL | 1004210000 | 1 | 8.141501, 123.778852 | 8.151033, 123.850231 | 7.928 | city hall |
| Oroquieta | MISAMIS OCCIDENTAL | 1004209000 | 1 | 8.450880, 123.747894 | 8.485886, 123.807777 | 7.650 | town place node |
| Opol | MISAMIS ORIENTAL | 1004321000 | 1 | 8.425924, 124.498030 | 8.521074, 124.574178 | 13.494 | city hall |
| Tagoloan | MISAMIS ORIENTAL | 1004324000 | 1 | 8.534958, 124.794449 | 8.539420, 124.753820 | 4.495 | city hall |
| Davao | DAVAO CITY | 1130700000 | 8 | 7.262698, 125.403394 | 7.064454, 125.607715 | 31.529 | city hall |
| Nabunturan | DAVAO DE ORO | 1108209000 | 1 | 7.545247, 126.024400 | 7.603237, 125.969315 | 8.857 | city hall |
| Tagum | DAVAO DEL NORTE | 1102319000 | 1 | 7.418753, 125.796579 | 7.440791, 125.826471 | 4.107 | city hall |
| Kidapawan | NORTH COTABATO | 1204704000 | 2 | 7.040204, 125.077115 | 7.008389, 125.091627 | 3.883 | city hall |
| Libungan | NORTH COTABATO | 1204705000 | 1 | 7.279629, 124.537073 | 7.245972, 124.512372 | 4.629 | city hall |
| Midsayap | NORTH COTABATO | 1204709000 | 2 | 7.160934, 124.523875 | 7.189191, 124.532716 | 3.290 | city hall |
| Glan | SARANGANI | 1208002000 | 1 | 5.761371, 125.332453 | 5.821603, 125.204513 | 15.658 | city hall |
| Santo Niño | SOUTH COTABATO | 1206318000 | 1 | 6.460055, 124.667295 | 6.428255, 124.679733 | 3.794 | city hall |
| General Santos | SOUTH COTABATO | 1230800000 | 1 | 6.129548, 125.113433 | 6.113065, 125.171727 | 6.701 | city hall |
| Tacurong | SULTAN KUDARAT | 1206511000 | 1 | 6.660803, 124.675652 | 6.692538, 124.675807 | 3.529 | city hall |
| Cantilan | SURIGAO DEL SUR | 1606805000 | 1 | 9.319572, 125.819032 | 9.336134, 125.977257 | 17.459 | city hall |
| Cotabato | COTABATO CITY | 1908703000 | 1 | 7.203511, 124.212189 | 7.223947, 124.246188 | 4.385 | city hall |
| Marawi | LANAO DEL SUR | 1903617000 | 1 | 8.027226, 124.306821 | 8.001246, 124.284450 | 3.796 | city hall |

## Unresolved areas

- Capas, TARLAC (0306904000); original municipality coordinates retained.

## Six supplied corrections

- No. 285, JMC DIALYSIS CENTER: keep; final street at 15.492754, 120.595555. Tag appended verbatim: WEB CHECK (Dec 2, 2026): PhilHealth address in San Nicolas, Tarlac City kept; earlier match to a same-named street in Capas rejected.
- No. 340, PRIME DIALYSIS CENTER INC.: keep; final city_center at 14.589296, 120.981641. Tag appended verbatim: WEB CHECK (Dec 2, 2026): NOT CONFIRMED. PhilHealth: Tondo, Manila; OpenStreetMap: a same-named clinic in Rosario, Pasig (possibly another branch). Kept at PhilHealth address. Verify by phone.
- No. 377, EASTERN MARIKINA DIALYSIS CENTER: move; final facility at 14.620708, 121.103241. Tag appended verbatim: CORRECTED (Dec 2, 2026): moved to the clinic's own OpenStreetMap entry on Marcos Highway at the Marikina–Cainta boundary. Verify.
- No. 421, ACCUTEQS DIAGNOSTICS: keep; final barangay at 14.642050, 120.993758. Tag appended verbatim: WEB CHECK (Dec 2, 2026): sources conflict (QC vs Caloocan) but agree on A. Bonifacio Ave. near La Loma. Kept at Brgy. San Jose, QC.
- No. 938, FRESENIUS KIDNEY CARE: move; final street at 7.069967, 125.599968. Tag appended verbatim: CORRECTED (Dec 2, 2026): address confirmed by Fresenius (Juliana Arcade, San Pedro Ext. cor. Marfori St., Davao City); point approximate, Bankerohan.
- No. 939, FRESENIUS KIDNEY CARE: move; final building at 7.095178, 125.613150. Tag appended verbatim: CORRECTED (Dec 2, 2026): address confirmed by Fresenius (4F Metro Davao Medical & Research Center, J.P. Laurel Ave., Davao City).

## Validation and method

Reused search, hav, and other helper definitions from geocode_fdc.py without running its original batch. Reused geocoding_cache and the same PSGC high-resolution boundaries. Nominatim requests were sequential, at least 1.1 seconds apart, with User-Agent RenalCareMatters-DialysisGeocoding/1.0 (admin@renalcarematters.com). Every response is cached by URL, including empty/error responses. Hall searches precede place-node searches, followed by a Poblacion polygon representative point. Only city/town/municipality place nodes qualify for the node fallback. All relocated city-center points pass municipality coverage validation after six-decimal rounding. Manila district codes use the same Manila polygon union convention as the original helper. Supplied move corrections are applied exactly even if boundary validation differs.

Rows at barangay level or better are unchanged except the explicitly supplied corrections and the added point_source column. Existing proximity notes are historical from v1 and were preserved; they were not recomputed. City centers are area-level approximations, not verified clinic locations. Distance-to-centroid fields were recomputed for relocated and corrected rows.

Final pass used only cached responses. New requests were made during earlier passes and every response remains cached. See city_center_run.log for the final pass and geocoding_cache for response timestamps and raw results.

Boundary source: https://github.com/faeldon/philippines-json-maps (same release v1.1.1, PSGC 2026-3q files as v1). OpenStreetMap attribution: https://www.openstreetmap.org/copyright . Nominatim policy: https://operations.osmfoundation.org/policies/nominatim/ .

## Request errors

None.

## Executed output checks

Passed: 1,012 rows in both outputs with identical row order, properties, and coordinates; all 204 city-center points covered by their PSGC municipality polygons after rounding; all three supplied move coordinates and precisions exact; all six correction tags appended verbatim; all other barangay-or-better row fields preserved.
