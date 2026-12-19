**REGISTRO DE CORRECTOR MAESTRO — SANEAMIENTO INTEGRAL HOST — MANIFIESTO DE RAMAS**

Orden: https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7867211725  
Inspección de referencia: https://github.com/robdor80/Videojuego_StarTrek/pull/331#issuecomment-7867086724  
Corte auditado: `d1171225616d688317511b26cbc031c659e730df`; comparado con main y confirmado idéntico al preparar este registro.

Manifiesto derivado de los datos de la inspección INSPECCION-GLOBAL STL HOST REV-01. Los SHA son las puntas auditadas, **no una certificación actual del estado de cada rama ni una ejecución de borrado**. Solo son elegibles las 21 del primer listado tras recotejo de SHA, ascendencia, commits exclusivos, protección/reglas, PR abiertas (head/base), referencias y dependencias locales/externas. Cualquier incertidumbre conserva la rama. El script deberá operar por lista cerrada y lease explícito del SHA; modo simulación por defecto y aplicación expresa. No tocar main, ramas locales ni otras refs.

**21 candidatas — rama | SHA de Data**
```text
chatgpt/h06-c05-fix-slate-ubt-20261122 | 39f68b3a9c4e36504b434578bf6ccb3d5c3e47af
chatgpt/h06-c05-m1-acta-certificacion-20261123 | e926a38d9532ac344d2485ade64a3692068b83f5
chatgpt/h06-ia03c05-preparacion-m1-20261122 | 24c4782bd50a361f4dfe792d9ec69488fb4c0506
chatgpt/host-ia03b03-01-arquitectura-20261120 | 5f4b4a417a160af22de0dcaab21b2e0b008bd422
chore/f11-a02-02-historical-ci-scope-20261113 | d314ba561772af58eef817153b3a9b7edbb0a830
codex/host-h02-session-owner | b8a51f6b3ef3c63677e8d4e866a520c6972617a8
codex/host-h03-player-identity | 8ec3bec8fffb6077d0d1dc5af87dade0fd343132
codex/host-ud0303-i4-historical | db4220e8601c50fb05cd0c3deba41ecaf1908478
codex/migracion-ue-5.9.0 | 08d1f1a24fa617a885d96bc13212e589eb57cd3e
design/f11-p05-a02-03-host-boundary-20261111 | 1e3512a75c0c4b90648f9f8525c099bd786437dd
docs/h07-auditoria-cierre-20261127 | 849cf8ad0d14513b584b8c61bd404ce5e31ec728
docs/h07-p01-auditoria-contrato-20261123 | b159019eeb40a39457dbb90e498f233788fef9ec
docs/host-h03-identidad-contratos-20261113 | b28d22d11487fbf399fa27f36002d4f5210c961e
docs/host-h04-acta-fusion-20261113 | 8d7e4f59c83937e69cc3829e9b26db2526d7f37e
feat/host-ud-03-02-i2-compatibility | 7a5d5875407a93b44c7a247da984546dacd61c90
feat/host-ud-03-02-i3-compatibility | 56aa095537ca7c2cec054eddbe3f74b6e7be4586
feat/host-ud-03-02-i3-recertification | ad9ecbea36b14f5df0e11e2d552583520f539ece
integration/h07-p01-h08-ci-20261127 | b159019eeb40a39457dbb90e498f233788fef9ec
integration/h07-p03-h08-ci-20261127 | 07bd012422c22a137aff0af0adc0aadec8281342
integration/h07-p05-h08-ci-20261127 | 9ad935d0976978db6b8463f069834cf04e900018
native/f11-p05-a02-03-host-reader-20261111 | e63416f1ab7d0692975490dc1a4c2b21439f4bfc
```

**59 a conservar (7 integradas con referencias, 52 divergentes) — rama | SHA de Data**
```text
chatgpt/host-h06-ia03b01-arquitectura-s04-v2-20261120 | 799c23eaaea8d3785af88d48add3c3348ccfd66a
chatgpt/host-h06-ia03c01-contratos-unreal-20261121 | cb633b4ba3097a872c6901fdd6191a5c0e245c0b
codex/cor-05-c2-f06 | 5f6da500ab3a76e1df06df6cc92d88f1e123f4e3
codex/val-cor-03b | 2b2280ed4f2a4785aadb8c60f29a073ec99f472a
feat/host-h07-p03 | 07bd012422c22a137aff0af0adc0aadec8281342
feat/host-h07-p05-ue-h06-windowed | 9ad935d0976978db6b8463f069834cf04e900018
feature/host-h04-persistencia-recuperacion | 8dc665025153bf4b18b6c12436642768f0f8c249
audit/f11-p05-a02-02-certificacion-20261111 | c8d0fb11c2ef560b12cda8b62364fe89240a9d4c
chatgpt/host-h06-ia03c04-diseno-ux-20261121 | f757a7990f024fce0e6d4dc6ab9e1c188de41889
chatgpt/host-ia03a-auditoria-f10 | 2a497d5131e6edbfbb03ccf57d8657329b9e9479
codex/f10-h06-p06-candidate-20261114 | 08e43e6bdcb0cb851912997dcab71090cc2bbe0a
codex/f11-p05-a02-01-first-promotion | 620badb781a3b5505325621e7c12109bd4379d39
codex/h06-ia01-central-ai | cd5c2de54efef559e81efc3164100f6600758964
codex/h06-ia02-f10-openai | dd9cb8ec1d2b373724a8703692f9a3eeec81422c
codex/h06-ia03c03-academy-unreal | df1c1e1096bbe39222a72ff99f9c6b1e60f32278
codex/h06-ia03c04-academy-menu | 5b98f3a510b98b23712f1b1eea2f79445f4eeb8f
codex/h06-p06-a2-species-maturity | be38b1ab27abfb77ffc053d87855d58b17f147f1
codex/h06-p06-a4-biography-evidence | 80bd8ad84d736726c72a0c195abfe126a61680a5
codex/h06-p06-a6-initial-background | bdfdba51851deec5288a6722113e8bfc10d4e77b
codex/h06-p06-a-biography-20261114 | bb0773bef0fd76749768e50f77afba4f06c53bed
codex/h09-p03-c01-factibilidad-core | 53472aea0ee9cbd10472dac26cb38c3a6484b898
codex/host-h06-ia03a-f10 | 1ae2013ebda95109b360c00644bbf34b3f51c827
codex/host-h06-ia03c02-academy-native | a5a10a56ae8454d2ecb670ad7c1400427ddcdd33
codex/host-h06-p06-20261113 | b76435b16a09d1c29c5938470da0d373b6171000
codex/host-h09-p03-c02-navegacion | dddcf94473ac625ccc5aefe75ce0ac4343b343db
codex/host-ia03b02-s04-canonical | 551653e36d7883bbd981ab6e7bd5d4100d33e474
codex/host-ia03b03-02-vinculo-academy | 0ce755894852474ed3826d2ed85bc51b198fda0b
codex/host-ia03b03-03-persistencia-academy | d51e73d287d717f8f98b53913574c0a83fe132f6
design/f10-h06-p06-candidate-factory-contract-20261114 | 0acc6b7ba6761372dfb4222872a9772a1c4f3619
design/f11-p05-a02-00-personnel-contract-20261111 | 7501ac54797ea10dd1ed1e70abbf19cb0e00c4fa
design/f11-p05-a02-03-issuer-security-handoff-20261111 | 2041a06581ac21b75a1d04fc0ad49e0e09bbbffb
design/h06-p06-a3-evidence-semantic-contract-20261114 | 4a767ef768659b1bb780167777f7ad7a5eff8eb4
design/h06-p06-a5-antecedentes-iniciales-20261114 | d000527c27289ce729194d45af13471f2095e32a
design/h06-p06-a7-madurez-individual-20261114 | 37ab3ee02d4971fce6d8e597c7c5652dc9d522b7
design/host-h01-arquitectura-contratos-20261111 | e67ba92b82e7f888ac8ebfe80c92d3e03f1929b0
design/host-h06-p01-plan-20261113 | ba5b5259d35bbf4ecc992bb26e4e178a38d0e4c9
design/host-h06-p06a-biography-precheck-20261114 | 4865d35b85f221a37de19d482faae726de8d03c3
docs/auditoria-host-h00-h13-20261120 | fce07c40631c691b3cbbfae84305260d931adf9f
docs/h06-f10-openai-servicio-comun-20261115 | 9c77b0625f913e4c79c06cc453cbe0ce18c844cf
docs/h06-f10-tres-contratos-preacademia-20261115 | 00cfd0b442566dcef3d2daa1efd26d834ca65c12
docs/h06-p06-cierre-funcional-real-20261114 | aaf13462fde734b3f676a47bfd0c4a4418558054
docs/host-deuda-historica-20261208 | f9a23ee66141ab851c300df6a500cf64f864cf3a
docs/host-h00-auditoria-gobierno-20261111 | 5a6e2dc53901a0afd5fd1d6b21739efdbfc2c819
docs/host-h05-auditoria-cierre-20261113 | abe8840cfb5f4c2fff781535a2aa5687cf871e35
docs/host-h05-contratos-m0-20261113 | 7a1901653733c8dd55d48a943de56474ebd61034
docs/host-h06-auditoria-parcial-20261113 | ed27a7fa2f738d867b6b759e43fdef8ca4ef2aca
docs/host-h06-p06-cadet-bootstrap-20261113 | f8dc24b0fa03553725cf29b1e8c41e943fed5ada
docs/host-h08-p01-event-contracts-20261123 | 5fd4da06fc1515525e9170a3a228e4580951cfbb
docs/host-h09-p01-acta-cierre-20261127 | acc8d2aaf0ac772bb2bc814dee59714425ab7710
docs/host-h09-p01-inventario-consola-20261123 | 729272b0b802adbf38dc9ce88482b66d431fe3aa
docs/host-h09-p03-c02-ubicacion-carta-20261127 | e32fd060f67ca03e809e16ca8786e9665188ec6f
docs/host-h09-p03-nav-conn-preparacion-20261127 | 25c5658e74ddce217c95e58290fedc1278163fce
feat/host-h08-p02-event-delivery | 3738da7b8def7ccf0eeff8bd13a817dbc9808784
feat/host-h08-p03-core-clock-20261123 | dd98d688ff2860e403c31a400dad27d7278025ab
feat/host-h08-p04-notifications-20261123 | 7508e6bea1f798cec98dc996a6e542ea5d79aa85
feature/host-h05-pasarela-m0 | 43d2adb6d69509b3b222511010db6b1dc3cdd4b0
feature/host-h06-ue-m1 | b0e502b56843a0f031c8f5b27441056e662962bd
fix/h06-f10-edad-declarada-sin-madurez-extra-20261114 | f769a115633e2179d5e90f61c3fb4e7f3eadbd65
fix/host-existing-quality-20261120 | a480ae0d0701e8a737973074ec4bbd546729eb1e
```

**Dependencias abiertas adicionales fuera del lote:** #236 `feat/f06-b-world-generation-reference-20261128` (`0263ed09fd28abba674cf91ce600e757bfbb2792`); #95 `feat/f07-lcars-sensores-panoramica-20261110` (`9c2973e7b13e1be2e6fa0a64c1f83c2792958fa6`). Preservar también toda rama fuera de la lista cerrada de 21.

Una única PR nueva de ejecución para HOST-01/02/03, regresiones focales, CI ordinaria, manifiesto, script y evidencias de la limpieza. Sin recertificación, MSI para pruebas, cambios ABI/pin CoreRPG ni nuevas funcionalidades. Auditoría PGAD única después de las correcciones y limpieza verificadas; Control Maestro ratificará y fusionará si procede. Estado: preparación del encargo, **0 ramas eliminadas por este registro; auditoría final no solicitada aún**.
