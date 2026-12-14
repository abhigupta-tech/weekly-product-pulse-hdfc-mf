# Weekly Product Pulse: HDFC Mutual Fund app

**Source:** 256 Play Store reviews, 7 Sep to 28 Nov 2026

## Top themes
1. **Login (67 reviews, about 60% of problem reviews):** users can't get in. The keypad vanishes on mobile-number entry, MPIN and biometric fail, "invalid credentials" appears.
2. **App failing (26):** crashes, errors, slow or failed transactions.
3. **Usability (11):** the new version feels harder to use than the old one.

## User voices
- "Security Violation Detected! Policy violation: Untrusted keyboard found."
- "Most of the time it shows login error and any transaction takes lots of time and at last it shows error"
- "The old version was really user friendly!Since last six months the new App introduced and this is not easy to use!" (sic)

## Key observation
Complaints cluster after updates and block users before they can invest or check their portfolio. The share of 1-2 star reviews fell from about 66% (v2.7.7) to 35% (v2.7.8) and 14% (v2.7.9), so the latest release is better, though one v2.7.9 user still reports a "secure connection" failure. Counts per version are small, so this is a signal, not proof.

## Actions
1. Fix the Android mobile-number keypad bug and test on budget phones (for example the Redmi 14C).
2. Add a release gate: test login, MPIN, biometric and keyboard-security checks before each release, with staged rollout.
3. Show clear in-app help when login fails, and ask users what they miss from the old version.
