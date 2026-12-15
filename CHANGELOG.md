# Changelog

## v1.1.5 (2026-12-15)

### Bug fixes

- Redact userid and addedby, update fixtures with new api fields ([`2f72c44`](https://github.com/kohlerlibs/aiokem/commit/2f72c4423a7ec5520ab604e55b050b629b83255e))

### Documentation

- Add claude.md pointing to agents.md ([`e83bc81`](https://github.com/kohlerlibs/aiokem/commit/e83bc81c1b9d6a6a72a966af962b0f183c1aa9dc))
- Add agents.md ([`32ae607`](https://github.com/kohlerlibs/aiokem/commit/32ae607981c1c955b320174aebbd7b2ea4742998))

## v1.1.4 (2025-06-10)

### Bug fixes

- Add me to authors ([`96f56fa`](https://github.com/kohlerlibs/aiokem/commit/96f56fa453febe574c42678418e3a426ba5fed0b))

## v1.1.3 (2025-06-10)

### Bug fixes

- Adjust pytest parameterize ([`55a8a50`](https://github.com/kohlerlibs/aiokem/commit/55a8a5051c53830c50a0861c54a9d6581622ac6e))

## v1.1.2 (2025-06-10)

### Bug fixes

- Unredact fixture file ([`469b269`](https://github.com/kohlerlibs/aiokem/commit/469b269845e3962a92921056444e1fd9ef21bf79))

## v1.1.1 (2025-06-10)

### Bug fixes

- Improve test coverage ([`f253432`](https://github.com/kohlerlibs/aiokem/commit/f253432838ed37d30a18d7ef62d8fc2f58bd4949))

## v1.1.0 (2025-06-10)

### Features

- Additional methods for alarms, events, notifications, home, service notes ([`aa9c3f7`](https://github.com/kohlerlibs/aiokem/commit/aa9c3f76fff4ea6b860541c821677110cd068628))

## v1.0.1 (2025-06-02)

### Bug fixes

- Power values are negative ([`32a515d`](https://github.com/kohlerlibs/aiokem/commit/32a515df11546bd3bddd466fe6b97379c177bf67))

## v1.0.0 (2025-06-02)

## v0.5.12 (2025-05-24)

### Bug fixes

- Timestamps across different controllers ([`cc25a2c`](https://github.com/kohlerlibs/aiokem/commit/cc25a2c4f5a9653762fd1af03e46ceaadd1d7bdc))

## v0.5.11 (2025-05-20)

### Bug fixes

- Adjust timestamps with no time-zone ([`cb33173`](https://github.com/kohlerlibs/aiokem/commit/cb331739757b06e6525365e9db141a3c4a67e2d3))

## v0.5.10 (2025-05-04)

### Bug fixes

- Set client timeout ([`8e1358c`](https://github.com/kohlerlibs/aiokem/commit/8e1358ccc4a5b81fccd9f1f1fba1ff67154277ed))

## v0.5.9 (2025-05-02)

### Bug fixes

- Reverse mac address in homes ([`64c8011`](https://github.com/kohlerlibs/aiokem/commit/64c801195c84e0ea220389ab63ffd7b1b7094743))

## v0.5.8 (2025-05-02)

### Bug fixes

- Reverse mac address ([`26e45cc`](https://github.com/kohlerlibs/aiokem/commit/26e45cc86491094e09202efbcb51d3b1f78ef3f1))

## v0.5.7 (2025-05-02)

### Bug fixes

- Retries ([`5b6616c`](https://github.com/kohlerlibs/aiokem/commit/5b6616cc15e1895cd32132766894a61033aa90aa))

## v0.5.6 (2025-04-29)

### Bug fixes

- Use callback rather than inheritance ([`74a4a0c`](https://github.com/kohlerlibs/aiokem/commit/74a4a0c2a6b63045e9a67db8c95d24fc6cdd8c81))

## v0.5.5 (2025-04-29)

### Bug fixes

- Return subject as unique id ([`039719a`](https://github.com/kohlerlibs/aiokem/commit/039719a2d387ba70255c1727ee21149ea427c5bd))

## v0.5.4 (2025-04-28)

### Bug fixes

- Refactor authenticate ([`9c7a4a2`](https://github.com/kohlerlibs/aiokem/commit/9c7a4a20f208204df76e0fb86f4fbf976a2a091e))

## v0.5.3 (2025-04-26)

### Bug fixes

- Add retry logic ([`05f633a`](https://github.com/kohlerlibs/aiokem/commit/05f633aadbc5dcab52c0983b14c32cb0f0dfdf77))

## v0.5.2 (2025-04-26)

### Bug fixes

- Use new api base url ([`2c95d36`](https://github.com/kohlerlibs/aiokem/commit/2c95d365de7753e8acee6885caa21141d3989d00))

## v0.5.1 (2025-04-22)

### Bug fixes

- Update docs for init ([`0c10eef`](https://github.com/kohlerlibs/aiokem/commit/0c10eef698463ce508629029bc1754579d303eb1))
- Require user to pass client session into init ([`a979e84`](https://github.com/kohlerlibs/aiokem/commit/a979e84b93fbe2fa808bd05352387ae1d9f4bff2))

## v0.5.0 (2025-04-20)

### Features

- Redact message fields ([`d803910`](https://github.com/kohlerlibs/aiokem/commit/d80391062fb70facf1252dbe13a4331223177e52))

## v0.4.0 (2025-04-19)

### Features

- Authenticate with refresh token ([`27d23e0`](https://github.com/kohlerlibs/aiokem/commit/27d23e008d47752adadba73c5f5b575a1bba8282))

## v0.3.0 (2025-04-17)

### Features

- Small code cleanups ([`98e912f`](https://github.com/kohlerlibs/aiokem/commit/98e912f56888a727fe1b0bb9f4409be77c091df0))

## v0.2.2 (2025-04-17)

### Bug fixes

- Add missing pytest-asyncio dev dep so tests run in ci ([`556215a`](https://github.com/kohlerlibs/aiokem/commit/556215a1704f81f128d365fe65572f1db0c6bfb5))

## v0.2.1 (2025-04-17)

### Bug fixes

- Process http_status 500 ([`6ab9e5a`](https://github.com/kohlerlibs/aiokem/commit/6ab9e5a18cd14c9230e7abc9a2d33286dd2b298a))

## v0.2.0 (2025-04-15)

### Features

- Refresh token and logging ([`27db367`](https://github.com/kohlerlibs/aiokem/commit/27db36790a141048c07b0760e6be2822aa011546))

## v0.1.0 (2025-04-15)

### Features

- Initial api to login and get data ([`4d21ce7`](https://github.com/kohlerlibs/aiokem/commit/4d21ce7a7c8c18d3034ec1b2baeae8de37d447bd))

## v0.0.0 (2025-04-14)
