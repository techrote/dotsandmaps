# Precision and blended shoulder results

See [protocol and exact prompt](run03-shoulder-register.md). Saved both usable outputs in the one `terra-run02-pilot` canvas; Godot left maximized.

| Arm | Attempt | Result |
|---|---|---|
| Precision | 108 | Invalid JSON (missing delimiter on strict parse); no admitted output; 523/1062 input/output |
| Precision | 109 | Valid 20 edits; 9,118 checked / 7,374 changed; 523/2207 tokens |
| Blended | 110 | Operator typo during insertion, manually cancelled before apply; excluded from matched comparison |
| Blended | 112 | Invalid JSON (missing delimiter on strict parse); no admitted output; 549/1176 tokens |
| Blended | 113 | Clean future-context retry; valid 11 edits; 8,678 checked / 7,672 changed; 549/1078 tokens |

Both valid outputs had zero skips and refusals. Precision 4-neighbour groups: 7374. Blended: 7672. Reduced saved silhouettes show neither gave an unmistakable three-step shoulder; the blended arm retained a more readable split between the feet at reduced scale, but used more cells overall. I would not choose a register from this pair. Same first-attempt syntax failure in both arms and a successful retry for each; tiny sample, not a rate estimate. Model-prompt mode throughout, not Direct JSON.

Devlog: a word with visual baggage helps only if you can see its consequence. Next precision/ornament replicate: move the detail to the *outer* contour, specify three equally spaced notches and keep the pose constant. Continue the existing plan with cropped-image reference/revision and Protect checks where not yet qualified; no new instance.

Row-major 128×128 u8 material crops, base64/zlib:
- Precision `ec19170894fb9065f977891a53c4e65a20f204a72b223415ff0bdcd7999efebc`: `eNrtm0FyxCAMBPWu/v/DUrk5ifEKVtKQRXOlyj1gYQTCZq1Wa01o6d86lw87GDh1/Lmo+c0/h89AYnyRAZAaAKkBkBrgtbT05je/+c3/SL748+sxIF7/xOu/OP+RpqDqFPipuWTiJwYGWgNESIxfN0CYxHjEeBYOMonVLB9qDAxaoMbAqIUaA/ctJMljgEyNx7kE/2SACjyPgZaPr4r0xQHQGCi2YGoH+8UA2hgArQFO6/9e3bfmH7UEbLgAqJadwt776HluPPzy3ccAn2HgJV6x9/2dfpcffKR+Em0ZH2PAfcZhMr4lpuTeUx7T8rc895Tz33dgUgNlRbfMeogYv2yguvCZWQ9S803NNzXf1PxHDzdNpV3PvJTnG2xt6S/pWt5EsCkqX9fUNX46xPKnHaDlE85HzSf+qtFk0SR44l34sYuC+2HTRaPQt/9j61r9Av5snWsD8GbrHjoBfY+6d1OXkiD+B6j5J/C1W+D/fQDyngNAaEB78WyDm3+FJ5C7Xv38dH0BsleHBw==`
- Blend `ed56b01a0874b3bf6df601c576487f10f704c4e38acbe7370e1ea291fc4226d8`: `eNrt2kESgCAMQ1HOxf0P5lZnBKUUAvRnLby4wdGaEiGEEEII2SD5FvxIfi4EHx//WD//DT7+1v77TvjT/cd++CK/Nfg6ewW/qwf+Mb6pBv6Q4Ots/J8t8PHxD/Y/OkT3yx0cu8X0U1y/9k0HHz+ALz1/FvLN7wBO5//afnWN2cNfx6+3wMfHd/YbDuAx9/9YbXj1w9f6Ls97k9/VzGHsovZnDp+0Qwf8ISXw/cevLRef5rcu8P4FYtLPmCKfIziqz9wrtk+ILhcLS8qL`
