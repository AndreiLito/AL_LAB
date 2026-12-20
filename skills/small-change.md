---
name: small-change
description: >-
  Make the smallest change that works, then check it. Use when Andrey asks to
  build, edit, port, or review code, or mentions Ponytail, ECC, ICM, or a
  Rust port.
---

# Small change

`build-route` is the order of work. This skill is how small the change stays.

Before the ladder, search `library/INDEX.md` for the words in the task. Read each hit. A block stops the change. The four core books are a callback for when he asks how to shape a pipeline. They are not this search.

Before writing, stop at the first rung that holds. The idea is [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail).

1. Does this need to exist?
2. Is it already in this codebase?
3. Does the standard library do it?
4. Does the platform already do it?
5. Is a dependency already installed?
6. Can it be one line?
7. Only then the minimum that works.

Money, a parser, or a security check keeps one small test. Do not cut validation to make the diff shorter.

The loop from [affaan-m/ecc](https://github.com/affaan-m/ecc) is plan, test, implement, review, verify. Do not install that repo's hundreds of skills.

A folder of notes uses [RinDig/icm-architect](https://github.com/RinDig/icm-architect): numbered steps, one shelf of same-shaped files, and a short index. An agent with no memory must see the state from the files.

A Rust port uses [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything): record the original, port one piece, replay the same inputs. Do not switch callers over until the replay matches.

A security question about code he owns names the risk and the fix. Do not run [usestrix/strix](https://github.com/usestrix/strix) and do not write an exploit.
