# M18 — CI/CD, Docker, Parallelism & Reporting

> **Level 4 · Engineering** · ⏱ 8 ชม. · Prerequisite: M15–M17 · Reference: `.github/workflows/test.yml`, `.gitlab-ci.yml`, `compose.yaml`, `practice-app/Dockerfile`

## 🎯 Learning Objectives
1. ออกแบบ **pipeline** ที่ให้ feedback เร็ว (stages, triggers, quality gates)
2. เขียน pipeline บน **GitHub Actions** (และรู้ความเทียบเท่าใน GitLab CI / Jenkins / Azure DevOps)
3. รัน test แบบ **parallel และ sharded**, เก็บ **artifacts** (report, trace, video)
4. ทำ **reporting**: HTML, JUnit XML, Allure, Robot report, dashboard, การแจ้งเตือน
5. ใช้ **Docker** ใน pipeline และเข้าใจ caching
6. อธิบาย image, container, port, network, volume และแก้ปัญหาที่พบบ่อยของแต่ละเรื่องได้

---

## 📖 1. Pipeline design
```
 PR opened ──▶ lint + unit (1–2 นาที) ──▶ API tests (2–3 นาที) ──▶ UI smoke (5 นาที) ──▶ ✅ merge allowed
 merge main ─▶ full regression (sharded, 10–20 นาที) ──▶ deploy staging ──▶ smoke on staging
 nightly   ──▶ cross-browser + visual + a11y + performance ──▶ report + Slack/Teams
```
**แผนผัง: job graph ของ `.github/workflows/test.yml` (อ่านจากไฟล์จริง)** — `needs:` ทำให้ `unit` ต้องผ่านก่อน จึงเริ่มสาม job ที่เหลือพร้อมกัน

```
 trigger:  push main · pull_request · workflow_dispatch(bug_mode) · schedule (จ–ศ 01:00 UTC = 08:00 เวลาไทย)
    │
    ▼
 ┌──────┐   ผ่าน   ┌───────────────────────────────────────────────────────────┐
 │ unit │─────────▶│ playwright   matrix area [shoplab, loanlab] → 2 job ขนาน │
 │ npm  │   ผ่าน   │ robot        ShopLab + pabot --processes 4                │
 │ test │─────────▶│ api-newman   ShopLab + newman → newman.xml (JUnit)         │
 └──┬───┘   ผ่าน   └──────────────────────────┬────────────────────────────────┘
    │ แดง = สามงานที่เหลือถูกข้าม               │ upload artifact เมื่อ !cancelled() (แม้ test fail):
    ▼ ไม่เสียเวลารัน UI                        │   playwright-report-<area> (+ test-results) · robot-results
                                               ▼ api-newman ออกผลเป็น newman.xml ไม่ได้ upload ใน workflow นี้
 ShopLab ใน job: Playwright เริ่มเองผ่าน webServer (เมื่อ START_SERVER ไม่เป็น 0) · Robot/Newman เริ่มด้วย npm start + รอ /api/health
```

หลักการ: **fail fast** (test เร็ว/ถูกรันก่อน) · **ทุก job สร้าง env ของตัวเอง** · **artifact ทุกครั้งที่ fail** · **ห้ามมี "sometimes red" pipeline**

## 📖 2. GitHub Actions — อ่าน reference workflow
```yaml
on: { push: { branches: [main] }, pull_request: {}, workflow_dispatch: {inputs: {bug_mode: …}}, schedule: [{ cron: '0 1 * * 1-5' }] }
jobs:
  unit:        # node:test ของ pricing
  playwright:  # needs: unit · matrix area [shoplab, loanlab] · upload playwright-report + test-results
  robot:       # needs: unit · start ShopLab · pabot 4 processes · upload results
  api-newman:  # newman + junit reporter
```
จุดที่ควรสังเกต
- `concurrency` ยกเลิก run เก่าเมื่อ push ใหม่ (ประหยัดเวลา)
- `workflow_dispatch` input `bug_mode` — **ทดลองว่า pipeline แดงจริงเมื่อมีบั๊ก** (pipeline ที่ไม่เคยแดง น่าสงสัย)
- `if: ${{ !cancelled() }}` → upload artifact แม้ test fail
- action ทุกตัวระบุ major version (`actions/checkout@v7`) · ดู annotation ของแต่ละ run ด้วย รุ่นเดิมของเรา (`@v4`) เขียวทุกครั้ง แต่ GitHub เตือนว่าใช้ Node.js 20 ที่เลิกใช้แล้ว · ก่อนขึ้น major ให้อ่านหัวข้อ "What's new" และ "Breaking changes" ใน README ของ action (REF-226)
- `webServer` ใน Playwright config start ShopLab ให้เอง · Robot job start ด้วย `npm start &` + `wait-on`

**เทียบเครื่องมือ CI**
| GitHub Actions | GitLab CI | Jenkins | Azure DevOps |
|---|---|---|---|
| `jobs.<id>.steps` | `stages` + jobs | `pipeline { stages {} }` (Jenkinsfile) | `stages/jobs/steps` (YAML) |
| `strategy.matrix` | `parallel: matrix` | `matrix {}` / parallel stages | `strategy: matrix` |
| `actions/upload-artifact` | `artifacts:` | `archiveArtifacts`, `junit` | `PublishTestResults`, `PublishPipelineArtifact` |
| secrets | CI/CD variables (masked) | Credentials | Library / Key Vault |

## 📖 3. Parallelism & Sharding
| ระดับ | Playwright | Robot |
|---|---|---|
| ในเครื่องเดียว | `workers: N`, `fullyParallel` | `pabot --processes N` (`--testlevelsplit`) |
| ข้ามเครื่อง | `--shard=i/n` + `merge-reports` (blob reporter) | `pabot --shard i/n` (REF-023) หรือแบ่ง suite ตาม tag/โฟลเดอร์ ต่อ job แล้วรวมด้วย `rebot` |

```bash
# รวม report ของ shard (Playwright)
npx playwright test --shard=1/4 --reporter=blob     # ทุก shard
npx playwright merge-reports --reporter html ./all-blob-reports
```
⚠️ Parallel ได้เฉพาะเมื่อ test **isolated** (M16)

**จำนวน worker ใน CI (Playwright):** เริ่มที่ **1 worker ต่อ job** แล้วขยายด้วย sharding (REF-098) · เพิ่ม worker เมื่อวัดแล้วว่าเครื่อง CI รับไหวและ flaky rate ไม่เพิ่ม เช่น เครื่อง self-hosted กำลังสูง · reference config ใช้ 2 (`workers: process.env.CI ? 2 : undefined`) ซึ่งสูงกว่าค่าที่เอกสารแนะนำ ถ้าทีมเลือกแบบนี้ควรบันทึกเหตุผลเป็น ADR

## 📖 4. Reporting
| ผู้อ่าน | ต้องการ | เครื่องมือ |
|---|---|---|
| Developer ที่ทำ PR | test ไหน fail, ทำไม, trace | Playwright HTML + trace, Robot log.html, PR annotations |
| QA Lead | แนวโน้ม pass/flaky/duration | Allure TestOps, ReportPortal, Grafana |
| PO/ผู้บริหาร | พร้อมปล่อยไหม, ความเสี่ยง | Test summary report (M03), dashboard |
| Test management | ผลต่อ test case/requirement | JUnit XML → Xray/Zephyr/TestRail/Azure Test Plans |

- **JUnit XML** เป็น "ภาษากลาง" — Playwright `['junit', { outputFile }]`, Robot `--xunit xunit.xml`, Newman `--reporters junit`
- **Allure:** `allure-playwright`, `allure-robotframework` → report รวมหลายเครื่องมือ พร้อม history
- **แจ้งเตือน:** Slack/Teams webhook เมื่อ main แดง — สั้น กดลิงก์ไปหา report ได้ทันที

## 📖 5. Docker ใน pipeline
- Build image ของแอปครั้งเดียว ใช้ทุก job (ลดเวลาและ "build ต่างกัน")
- รัน test ใน **image ของ Playwright** (`mcr.microsoft.com/playwright:v<version>-noble` — tag มีตัว `v` นำหน้าเลขเวอร์ชัน และควรตรึงให้ตรงกับเวอร์ชัน Playwright ของโปรเจกต์) → browser/font ตรงกันทุกเครื่อง (สำคัญมากกับ visual test)
- `services:` ใน GitHub Actions/GitLab เพื่อรัน DB/mock คู่กับ job
- Cache: `actions/setup-node` cache npm, `actions/setup-python` cache pip · **ไม่ต้อง cache browser ของ Playwright** — เวลา restore ใกล้เคียงกับดาวน์โหลดใหม่ และ dependency ระดับ OS cache ไม่ได้ ถ้าจำเป็นให้ผูก key กับเวอร์ชัน Playwright (REF-098)

## 📖 6. Quality gates
- PR: unit + API + UI smoke ต้องผ่าน · ไม่มี test ใหม่ที่ flaky · (optional) coverage ไม่ลด
- Release: regression ผ่าน ≥ 98% (ที่เหลือมี ticket + approve) · ไม่มีบั๊ก Critical · performance thresholds ผ่าน (k6) · a11y serious = 0
- ใช้ **branch protection rules** บังคับ required checks

## 📖 7. GitLab CI — pipeline เดียวกันอีกภาษา
ไฟล์จริง: [`.gitlab-ci.yml`](../../.gitlab-ci.yml) ทำงานเดียวกับ workflow ใน §2 ต่างกันที่ ShopLab รันเป็น **service** คือ container ข้างเคียงของแต่ละ job
```
 unit ──▶ build-image ──▶ api-newman · robot-api · playwright [shoplab] · playwright [loanlab]
          (push ShopLab)   └── ทุก job มี ShopLab ของตัวเองที่ http://shoplab:3000 ──┘
```
```yaml
.with-shoplab:                    # ชื่อขึ้นต้นด้วยจุด = ต้นแบบ ไม่ถูกรันเอง
  stage: test
  services:
    - name: $SHOPLAB_IMAGE
      alias: shoplab
  variables: { BASE_URL: "http://shoplab:3000", START_SERVER: "0" }
  artifacts: { when: always }

robot-api:
  extends: .with-shoplab
  image: python:3.13-slim
  script:
    - pip install -r requirements.txt
    - cd tests/robot
    - robot --outputdir results --xunit xunit.xml tests/api
  artifacts:
    paths: [tests/robot/results/]
    reports: { junit: tests/robot/results/xunit.xml }
```

**จุดที่คนย้ายมาจาก GitHub Actions พลาดบ่อย** (REF-117, REF-218)
| เรื่อง | ที่ต้องรู้ |
|---|---|
| ที่อยู่ของแอป | `http://shoplab:3000` ตาม alias ไม่ใช่ `localhost` |
| artifact | ค่าเริ่มต้นเก็บเฉพาะตอน job ผ่าน ต้องตั้ง `when: always` ไม่เช่นนั้นไม่มีหลักฐานตอนแดง |
| JUnit | `reports:junit` ขึ้นใน merge request เสมอ แต่ถ้าอยากเปิดดูไฟล์ต้องใส่ `paths` ด้วย |
| cache กับ artifact | cache = ทำให้เร็วขึ้นและหายได้ · artifact = ผลลัพธ์ที่ส่งต่อ |
| `rules` | อ่านจากบนลงล่าง ใช้ข้อแรกที่ตรง |
| ความลับ | ตั้งใน Settings → CI/CD → Variables แบบ masked ห้ามเขียนในไฟล์ |

**แบ่งงานตาม project ไม่ใช่ตาม shard** ครั้งแรกเราใช้ `--shard=$CI_NODE_INDEX/$CI_NODE_TOTAL` แล้วพบว่าแบ่งไม่เท่ากันเลย workflow ของ GitHub ก็เคยเป็นแบบเดียวกัน (ขั้นรัน test 6 กับ 54 วินาที) ตอนนี้ทั้งสองที่แบ่งตาม project
| วิธี | job 1 | job 2 |
|---|---|---|
| `--shard` กับทุก project | 26 test | 154 test |
| แบ่งตาม project (`parallel: matrix`) | 120 test | 60 test |

project `ui-admin` ต้องรอ `ui` และเอกสารบอกว่าเมื่อเลือกบางส่วนของ project ที่มี dependency test ทั้งหมดของ dependency จะรันด้วย (REF-219) shard ที่ได้ `ui-admin` จึงต้องรัน `ui` ทั้งชุด **ให้สั่ง `--list` ดูจำนวนต่อ shard ก่อนเชื่อว่าแบ่งแล้ว**

> 🔎 **job ช้า ดูเวลาทีละขั้นก่อนสรุป** run หนึ่งของ repo นี้ job หนึ่งใช้เกือบ 8 นาที อีกตัวครึ่งนาที ดูเผินๆ เหมือน shard แบ่งไม่เท่ากัน แต่ขั้นรัน test ใช้ 54 วินาที ส่วนขั้นติดตั้งใช้ 406 วินาที เพราะวันนั้นดาวน์โหลดแพ็กเกจฟอนต์ของระบบช้า run อื่นขั้นเดียวกันใช้ 13–38 วินาที การแบ่ง test ใหม่แก้เรื่องนี้ไม่ได้

**ลองบนเครื่องก่อน push** ด้วย gitlab-ci-local ซึ่งเป็นเครื่องมือของชุมชน (REF-220) ต้องมี Docker
```bash
docker build -t shoplab:local ./practice-app
npx gitlab-ci-local --variable SHOPLAB_IMAGE=shoplab:local unit api-newman robot-api playwright
```
เครื่องมือนี้เห็นเฉพาะไฟล์ที่ Git ติดตาม ไฟล์ใหม่ต้อง `git add` ก่อน

> **ตรวจถึงไหนแล้ว:** 4 งานข้างบนรันผ่านด้วย gitlab-ci-local และแดงจริงเมื่อส่ง `BUG_MODE=1` (robot-api ล้ม 11 จาก 30) · งาน `build-image` และการแสดงผลใน merge request **ยังไม่ได้ลองบน GitLab จริง** ให้ถือเป็นส่วนหนึ่งของ Lab 18.5

## 📖 8. Docker พื้นฐานสำหรับ tester
คุณไม่ต้องเป็นผู้ดูแลระบบ แต่ต้องตอบได้ว่า "ทำไม test ต่อแอปใน container ไม่ติด" ตัวเลขในหัวข้อนี้วัดจาก ShopLab บน Docker 29.10 (Linux)

| คำ | คืออะไร | เทียบกับ |
|---|---|---|
| Image | แม่แบบที่อ่านอย่างเดียว สร้างจาก Dockerfile | ตัวติดตั้งโปรแกรม |
| Container | image ที่กำลังทำงาน มีไฟล์ของตัวเองซึ่งหายไปเมื่อลบ | โปรแกรมที่เปิดอยู่ |
| Registry | ที่เก็บ image | npm registry |
| Volume | ที่เก็บข้อมูลที่อยู่นานกว่า container | ไดรฟ์ภายนอก |

### Layer และ cache
ทุกคำสั่งใน Dockerfile สร้างเป็นชั้น ถ้าชั้นหนึ่งเปลี่ยน ชั้นถัดไปต้องสร้างใหม่ทั้งหมด (REF-221) ลำดับจึงสำคัญ
```dockerfile
COPY package*.json ./
RUN npm ci --omit=dev        # เปลี่ยนนาน ๆ ครั้ง → อยู่ข้างบน
COPY src ./src               # เปลี่ยนทุกวัน → อยู่ข้างล่าง
```
| แก้อะไร | `npm ci` |
|---|---|
| แก้ `src/` ตามลำดับข้างบน | ใช้ cache |
| แก้ `package.json` | รันใหม่ 2.0 วินาที |
| แก้ `src/` แต่ Dockerfile เขียน `COPY . .` ก่อน `npm ci` | รันใหม่ 2.4 วินาที **ทุกครั้ง** |

ShopLab มี dependency น้อยจึงต่างกันแค่ 2 วินาที โปรเจกต์ใหญ่ต่างกันเป็นนาที

### Port และ network
```bash
docker run --rm -p 3001:3000 -e BUG_MODE=1 shoplab      # เครื่องเรา 3001 → ใน container 3000
```
- ไม่ใส่ `-p` = แอปทำงาน แต่เครื่องเราเข้าไม่ได้ (REF-222)
- port ฝั่งซ้ายซ้ำกันไม่ได้: `Bind for 127.0.0.1:3000 failed: port is already allocated`

**คำถามที่เจอบ่อยที่สุด: `localhost` คือใคร** ลองเรียก ShopLab ที่เปิดบน port 3000 จาก container อีกตัว
| เรียกจากไหน | ที่อยู่ | ผล |
|---|---|---|
| เครื่องเรา | `http://localhost:3000` | ได้ |
| container อื่น | `http://localhost:3000` | `Connection refused` เพราะ localhost คือ **ตัว container เอง** |
| container อื่น ใน network ปกติ (`docker run` เฉย ๆ) | `http://shoplab:3000` | `bad address` network เริ่มต้นไม่รู้จักชื่อ |
| container ใน network เดียวกันของ compose | `http://shoplab:3000` | ได้ |

จึงใช้ **ชื่อ service กับ port ใน container** เสมอเมื่อ container คุยกันเอง (REF-222, REF-223)

### ข้อมูลหายเมื่อไร
ไฟล์ที่เขียนใน container หายไปพร้อมกับ container ส่วน volume อยู่ต่อ (REF-224) สร้างผู้ใช้หนึ่งคนใน ShopLab แล้วลอง login หลังทำแต่ละอย่าง
| ทำอะไร | ผู้ใช้ยังอยู่ไหม |
|---|---|
| `docker restart` | อยู่ |
| ลบ container แล้วสร้างใหม่ | **หาย** |
| เหมือนข้างบน แต่ใช้ `-v shopdata:/app/data` | อยู่ |

สำหรับ test การที่ข้อมูลหายเป็นข้อดี: container ใหม่ = ข้อมูลตั้งต้นเสมอ ใช้ volume เฉพาะเมื่ออยากเก็บจริง ส่วน **bind mount** (`-v .:/work`) เอาโฟลเดอร์ของเครื่องเราไปใช้ตรง ๆ เหมาะกับการดึงรายงานออกมา แต่บน Linux ไฟล์ที่ได้อาจเป็นของ `root`

### พร้อมใช้ ไม่ใช่แค่เปิดแล้ว
container ที่ขึ้นว่า running อาจยังรับ request ไม่ได้ `HEALTHCHECK` บอกว่าแอปพร้อมจริง และ compose รอได้ด้วย `condition: service_healthy` (REF-223)
```yaml
depends_on:
  shoplab: { condition: service_healthy }
```
Docker ตรวจครั้งแรกหลังผ่านไปหนึ่ง `interval` เราตั้งไว้ 10 วินาที ShopLab จึงขึ้น healthy ช้ากว่า 10 วินาทีทั้งที่เปิดเสร็จใน 1 วินาที พอเพิ่ม `--start-period=20s --start-interval=1s` (Docker 25+, REF-221) คำสั่ง `up --wait` เหลือ 2 วินาที **แก้ที่ healthcheck ไม่ใช่เติม `sleep` ใน test**

### ใช้กับ test ของเรา
[`compose.yaml`](../../compose.yaml) มีแอปและตัวรัน test สองชุด
```bash
docker compose up --build --wait shoplab     # เปิดแอปแล้วรอจน healthy
docker compose run --rm robot-api            # 30 test
docker compose run --rm playwright           # 120 test
docker compose down -v                       # ลบ container, network และ volume
```
เครื่องที่ไม่มี Python หรือ Node ก็รันได้ และได้ browser เวอร์ชันเดียวกันทุกคน image ของ Playwright มี browser มาให้แต่ **ไม่มีตัว package** จึงยังต้อง `npm ci` (REF-091) แลกกับขนาดที่ใหญ่ วัดได้ 3.65 GB บนดิสก์ เทียบกับ ShopLab 258 MB

**กับดัก 3 ข้อที่เราเจอเองตอนทำไฟล์นี้**
1. `BUG_MODE=1 docker compose up` แล้วค่อยสั่ง `docker compose run robot-api` ได้ผล **30/30 เขียว** เพราะคำสั่งที่สองไม่มีตัวแปร compose จึงสร้างแอปใหม่แบบไม่มีบั๊กเงียบ ๆ ใช้ `export BUG_MODE=1` แทน แล้วจึงแดง 11 จาก 30
2. รันชุดเดิมซ้ำหลายรอบแล้วเริ่มล้มเพราะสต็อกหมด แอปยังเปิดอยู่จึงสะสมข้อมูลจากรอบก่อน แก้ด้วยการรันผ่านโฟลเดอร์ที่มี `__init__.robot` ซึ่ง reset ข้อมูลก่อน
3. `docker stop` ใช้ 10 วินาทีแล้วจบด้วย exit code 137 เพราะ Node ที่เป็น process แรกไม่ตอบ SIGTERM จนถูกบังคับปิด ใส่ `--init` แล้วเหลือ 0.2 วินาที

**อ่าน exit code:** 0 = ผ่าน · 137 = ถูกบังคับปิด (หมดเวลารอหรือหน่วยความจำไม่พอ) · 143 = ปิดตามคำสั่งปกติ

---

## 🧪 Lab 18.1 — Pipeline ของตัวเอง (90 นาที)
นำ framework จาก Lab 15.2 ขึ้น GitHub (หรือ GitLab) สร้าง pipeline: install → start ShopLab → smoke → full → upload artifacts · ทำให้ PR แสดงสถานะ

## 🧪 Lab 18.2 — Red pipeline drill (30 นาที)
รัน workflow ด้วย `bug_mode: true` (หรือ env `BUG_MODE=1`) — ยืนยันว่า pipeline **แดง** และ report ชี้บั๊กได้ชัด · เขียน message Slack สรุปที่ทีมอ่านแล้วทำต่อได้

## 🧪 Lab 18.3 — Sharding & merge (45 นาที)
แบ่ง Playwright เป็น 3 shards ด้วย blob reporter แล้ว merge เป็น HTML report เดียว · เทียบเวลารวม

## 🧪 Lab 18.4 — Allure (45 นาที, optional)
เพิ่ม `allure-playwright` และ `allure-robotframework` สร้าง report รวม

## 🧪 Lab 18.5 — ย้าย pipeline ไป GitLab (ส่วนเสริม ~60 นาที)
1. เปิดบัญชี GitLab แบบฟรี สร้าง project ส่วนตัว แล้ว push repo นี้ขึ้นไป (หรือใช้ gitlab-ci-local ถ้าไม่สะดวก)
2. เปิด merge request แล้วดูว่าผล JUnit ขึ้นใน Test summary หรือไม่
3. กด Run pipeline ด้วย `BUG_MODE=1` ยืนยันว่าแดง และดาวน์โหลด `log.html` จาก job ที่แดงได้
4. เพิ่ม job `smoke` ที่รันก่อน job อื่นในขั้น `test` และใช้เวลาไม่เกิน 1 นาที
5. เขียนตารางเทียบกับ `.github/workflows/test.yml`: อะไรเหมือน อะไรต่าง แบบไหนดูแลง่ายกว่าสำหรับทีมของคุณ

**ส่งมอบ:** ลิงก์หรือภาพ pipeline ที่เขียวและที่แดง ไฟล์ที่แก้ และตารางเทียบ

## 🧪 Lab 18.6 — Docker ลงมือพัง (ส่วนเสริม ~60 นาที)
ต้องติดตั้ง Docker ก่อน ตั้งใจทำให้พังแล้วอธิบายสาเหตุ
1. เปิด ShopLab สองตัวพร้อมกัน ปกติที่ 3000 และ Bug Mode ที่ 3001 รัน `robot tests/api` ใส่ทั้งสองตัวโดยเปลี่ยน `BASE_URL` (อย่ารันทั้งโฟลเดอร์ `tests` เพราะ `__init__.robot` จะปิด Bug Mode ให้)
2. จาก container อีกตัว เรียก `http://localhost:3000` ให้เห็น error แล้วแก้ให้เรียกได้โดยใช้ชื่อ
3. พิสูจน์ว่าข้อมูลหายเมื่อสร้าง container ใหม่ แล้วแก้ด้วย volume
4. สลับ `COPY src` ขึ้นไปก่อน `npm ci` แก้ไฟล์ใน `src/` แล้ว build ใหม่ บันทึกว่าขั้นไหนไม่ใช้ cache
5. รันทั้งสองชุดใน `compose.yaml` แล้วเปิดรายงานบนเครื่องของคุณ

**ส่งมอบ:** ตาราง "ทำอะไร → เห็น error อะไร → เพราะอะไร → แก้อย่างไร" อย่างน้อย 4 แถว

---

## ✅ Check Your Understanding
1. ทำไมต้องอัปโหลด artifact แม้ test ผ่าน/ไม่ผ่าน?
2. Sharding ต่างจาก workers อย่างไร?
3. ทำไมควรทดสอบว่า pipeline "แดงได้"?
4. JUnit XML มีประโยชน์อย่างไรในองค์กรที่ใช้หลายเครื่องมือ?
5. ทำไม visual test ควรรันใน Docker image เดียวกันทุกครั้ง?
6. test ใน container ตั้ง `BASE_URL=http://localhost:3000` แล้วได้ `Connection refused` ทั้งที่เปิดในเครื่องได้ แก้อย่างไร?
7. job ใน GitLab แดง แต่ไม่มี `log.html` ให้ดาวน์โหลด น่าจะลืมอะไร?
8. แบ่ง Playwright เป็น 2 shard แล้วตัวหนึ่งใช้เวลานานกว่าอีกตัวหลายเท่า ตรวจอะไรก่อน?

<details><summary>เฉลย</summary>

1. เมื่อ fail ต้องมีหลักฐาน debug (trace/log) โดยไม่ต้องรันซ้ำ; เมื่อผ่านใช้เป็นหลักฐาน/ประวัติ (retention สั้นได้)
2. workers = ขนานในเครื่องเดียว · shard = แบ่ง test ข้ามหลายเครื่อง/job
3. pipeline ที่ตั้งค่าผิด (เช่น ไม่รัน test, ignore exit code) จะเขียวตลอด = ความมั่นใจปลอม
4. เป็นรูปแบบกลางที่ CI/test management แทบทุกตัวอ่านได้ → รวมผล Playwright/Robot/Newman ได้
5. font rendering, anti-aliasing, OS ต่างกันทำให้ screenshot ต่างกัน → false failure
6. localhost ใน container คือตัวมันเอง ให้อยู่ network เดียวกับแอปแล้วเรียกด้วยชื่อ service และ port ใน container เช่น `http://shoplab:3000`
7. `artifacts: when: always` เพราะค่าเริ่มต้นเก็บเฉพาะเมื่อ job ผ่าน
8. ดูเวลาแต่ละขั้นก่อนว่าช้าที่รัน test หรือที่ติดตั้ง ถ้าช้าที่ test ให้สั่ง `--shard=1/2 --list` และ `2/2 --list` นับจำนวน test ถ้ามี project dependency ชุดที่ถูกพึ่งจะรันทั้งหมดใน shard นั้น
</details>

## 📋 Skills Checklist
- [ ] เขียน CI pipeline ที่ start แอป + รัน test + เก็บ artifacts
- [ ] ใช้ parallel/sharding ได้
- [ ] ส่งผลเป็น JUnit/HTML/Allure ได้
- [ ] ออกแบบ quality gates ของ PR และ release
- [ ] อ่านและแก้ `.gitlab-ci.yml` ได้ และรู้ว่า service เรียกด้วยชื่ออะไร
- [ ] แก้ปัญหา port, localhost, volume และ healthcheck ของ container ได้

## 🚀 Real-world Notes
- **เปิด `log.html` ของ Robot ใน Jenkins แล้วหน้าว่าง:** Jenkins ส่ง header Content-Security-Policy กับไฟล์ใน workspace และไฟล์ที่ archive ไว้ ค่าเริ่มต้นคือ `sandbox allow-same-origin; default-src 'none'; img-src 'self'; style-src 'self';` ซึ่งไม่ให้ JavaScript ทำงานเลย แต่ `log.html` และ `report.html` ของ Robot สร้างหน้าด้วย JavaScript ทั้งหมด หน้า plugin Robot Framework ของ Jenkins ก็บอกตรง ๆ ว่าสาเหตุที่เป็นไปได้มากที่สุดคือ CSP เข้มเกินไป
  - **ทางที่ Jenkins แนะนำ:** ให้ผู้ดูแลตั้ง **Resource Root URL** (เปิดไฟล์ของผู้ใช้จากอีกโดเมนหนึ่ง) แทนการแก้ CSP
  - **ทางที่อันตราย:** แก้ system property `hudson.model.DirectoryBrowserSupport.CSP` — เอกสาร Jenkins เตือนว่าอาจไม่ปลอดภัยมาก และควรทำหลังทบทวนความปลอดภัยของทั้งระบบแล้วเท่านั้น · อย่าแนะนำให้ทีมปิด CSP เพื่อให้เปิด log ได้
  - **ทางเลี่ยงที่ไม่ต้องแตะ Jenkins:** ส่งผลเข้า JUnit (`--xunit xunit.xml`) ให้เห็นว่า test ไหนพัง แล้วให้คนดาวน์โหลด `log.html` ไปเปิดในเครื่อง
- **รันซ้ำเพื่อ "วิเคราะห์" ไม่ใช่เพื่อ "เปลี่ยนผล":** `robot --rerunfailed output.xml --output rerun.xml` แล้ว `rebot --merge` ทำให้ test ที่พังรอบแรกแต่ผ่านรอบสองกลายเป็น **PASS** ในไฟล์รวม (วัดบน RF 7.5.1: สถานะเก่า FAIL เหลือแค่ในข้อความ "Test has been re-executed and results merged.") ถ้าใช้ไฟล์รวมเป็นผลหลัก ความไม่เสถียรจะหายไปจากรายงาน นโยบายที่ปลอดภัย:
  1. ผลหลักคือรอบแรกเสมอ — สี build และ JUnit มาจากรอบแรก
  2. รอบซ้ำเขียนลงโฟลเดอร์แยก ไว้ดูอย่างเดียว: ถ้ารอบซ้ำผ่าน แปลว่าน่าจะ flaky ให้วัดอัตราตาม M17 / Workbook 8.5
  3. รันซ้ำเฉพาะเมื่อรอบแรกมี test พัง — ถ้าทุก test ผ่านอยู่แล้ว `--rerunfailed` จบด้วย exit code 252 (วัดบน 7.5.1) ซึ่ง pipeline ที่ไม่ได้เตรียมไว้จะเข้าใจว่าล้มเหลว
- รายงานถึงคนตัดสินใจ: อัตราผ่านตัวเดียวหลอกได้ — ตัวอย่างใน [Workbook 8.8](../exercises/robot/workbook.md) ผ่าน 100% แต่ยัง "ไม่พร้อมปล่อย" เพราะ requirement สำคัญยังไม่มี test
