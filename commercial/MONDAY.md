# Monday: run the demo from this page

**Updated operational version:** [Open the incident room](operations/START-HERE.md), [populate the real consoles](operations/REAL-CONSOLES.md), and use the [current filming script](operations/SHOW.md). The checklist below remains a product-reference aid.

**On stage:** one browser, four tabs, no terminal and no policy changes. Open the [architecture](architecture.svg) and [copy-ready prompts A and B](../STEP-BY-STEP.md#2-incident-roaming--cisco-saas). Use licensed **test** tenants, not production or actual subscriber data.

## Rehearse first — in this order

1. **Secure Access:** On the demo workstation, open `https://policy.test.sse.cisco.com/`. Then open `https://chatgpt.com/`. In **Monitor → Reports → Activity Search → Web**, confirm the expected lab rule and identity. Check the site certificate against the approved lab inspection CA. **DNS activity alone does not count.** If this step fails, fix the [PAC, certificate or access rule](CONFIGURATION.md#2-mettre-le-navigateur-derrière-le-swg) before you test prompts. If the lab already routes Web traffic correctly, reuse that setup.
2. **Secure Access / Real Time DLP:** Follow [steps 4–5 here](VERIFIER-LE-LAB.md). Set `ORBIT-MWC-RT-CONTROL` to **Monitor** first and send the two synthetic prompts in separate new chats. Look for `Real Time / Monitored` for B. Change only that rule to **Block** and repeat **A → B → A**. Save one redacted screenshot of the real `Real Time / Blocked` event and the rule name. If there is no matching event, omit the live block. An AI Guardrails event is a separate test; this marker does not test it.
3. **Duo:** Open the test **Cisco Identity Intelligence** SSO link in a fresh browser session. Log in as the enrolled test user and approve only your own Duo request. In **Duo Admin Panel → Home → Full authentication log**, filter for the account and app; verify `Success` and the actual MFA factor. If it skips MFA, check the test-app policy and use a fresh session; do not change the global policy.
4. **Cisco Identity Intelligence:** Open **Identity Intelligence → Users → test user → Overview**. Confirm **Providers** has the sources you intend to show; use **Linked Users** only if you have verified the link. If data is missing, check the connected source and ingestion under [Duo + CII setup](CONFIGURATION.md#4-cii-et-duo--deux-preuves-didentité-hors-du-blocage-web). Have a redacted, real lab capture ready; do not wait for ingestion on stage.
5. **Cisco AI Defense:** If needed, [connect the test Secure Access tenant](CONFIGURATION.md#7-montrer-aussi-la-console-cisco-ai-defense) off camera. The documented prerequisites include at least one configured Secure Access AI Guardrails rule. In a separate discovery rehearsal, use the lab AI Guardrails rule in **Monitor**, send clean **A**, then open **AI Defense → Application Discovery**. Save a redacted capture if the ChatGPT row appears. Keep the AI Guardrails lab rule out of the live Real Time block test; use the verified discovery capture if both views are not available together. If discovery never appears, skip that segment.

**Go/no-go:** two clean rehearsals on the actual workstation. Do not call it a live Cisco block unless the matching DLP event exists. If needed, use a previously verified capture, or open `commercial/repetition.html` and explicitly say **“local simulation; no Cisco product connected.”**

## What to click and say — product by product

### 0:00 — Open the story

**Show:** the architecture. **Say:** “A traveler lands in Barcelona. The phone has signal but no mobile data. Lina at the help desk needs to write a two-sentence update. She can use AI, but the internal support note must not leave the company.”

### 0:40 — Cisco Secure Access: allow, block, allow

**Click:** ChatGPT → **New chat** → send **A**. Open **New chat** → send **B**. Switch to **Secure Access → Monitor → Reports → Data Loss Prevention → Events** and point at `ORBIT-MWC-RT-CONTROL` / `Blocked`. Open another **New chat** and send **A** again.

**Say:** “The first request is useful and gets through. I made one change: added an internal note represented by a public test marker. Secure Access blocked the request. This is the matching DLP event. When I remove the note, the help desk can keep working.”

### 3:25 — Cisco Duo: prove the human login

**Click:** open the CII application’s SSO link in the private window → approve your own Duo request on the test phone → show the prepared success record. Keep credentials, QR codes and any challenge number off screen.

**Say:** “Duo verifies the person opening the identity application. This is a separate login; it did not decide what happened to the ChatGPT request.”

### 4:05 — Cisco Identity Intelligence: show the account context

**Click:** **Users → test user → Overview → Providers**. Point only at sources visible in the test tenant. If you have a verified linked account, point at **Linked Users** as well.

**Say:** “Here’s what we know about this test identity across the connected sources. This gives the security team context; it is not the web block we just showed.”

### 4:45 — Cisco AI Defense: show the observed app

**Click:** **Application Discovery** → open the ChatGPT row you verified in rehearsal. Do not show an API key or raw prompt.

**Say:** “AI Defense shows that this AI application was used. When I need to prove that this particular request was blocked, I go back to the Secure Access DLP event.”

### 5:40 — Close

**Say:** “Same employee task, same application. The customer gets an update, and the internal note stays out of the request.”

That is the complete demo. [Restore the lab afterward](CONFIGURATION.md#6-retour-arrière). The exact tenant screens and verdict still have to be verified in your licensed environment; the local drill is not that verification.
