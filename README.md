# Singapore business number claim audit

An offline static audit compares documentation with Python source. It does not execute the inspected repository or query a registry. It inspects the root README and Markdown under docs, excluding fenced blocks, and examines Python calls without following symbolic links.

```
sg-uen-validation-claim-audit audit . --json
python3 -m sg_uen_validation_claim_audit audit . --verbose
sg-uen-validation-claim-audit audit . --ignore examples --fail-on medium
```

The command exits 0 for a pass, 2 for findings at the selected threshold, and 1 for usage or input errors. Prefix exclusions may be repeated. Positive claims without production evidence are high severity, or medium when evidence occurs only in tests. A negative claim contradicted by production evidence is high severity.

The recognized library calls are validate and is_valid from stdnum.sg.uen; appropriately named imported functions and methods also count. Computations and unrelated identifier checks do not establish this capability. Static analysis has limits; review findings manually.

```
documented-uen-validation-claim-false
documented-no-uen-validation-claim-false
```

## Matching hazards

```
validate uen
```

In tool docs it almost always names judging whether a string passes a UEN shape, but it can also name checking a business record in a registry, not a number judgement, so a doc that means that is a false positive the tool flags for a human.

```
uen validation
```

In tool docs it almost always names judging whether a string passes a UEN shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
uen validator
```

It almost always names software which judges whether strings pass a UEN shape, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
uen check
```

It almost always names judging whether a string passes a UEN shape, but it can also name a check on a company record, not a number judgement, so a doc that means that is a false positive the tool flags for a human.

```
check uen
```

It almost always names judging whether a string passes a UEN shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify uen
```

It almost always names judging whether a string passes a UEN shape, but it can also name confirming that a displayed number belongs to the right business, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
uen verification
```

It almost always names judging whether a string passes a UEN shape, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate uen format
```

It almost always names judging whether a string passes a UEN shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
uen format validation
```

It almost always names judging whether a string passes a UEN shape, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
valid uen
```

It almost always names a string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
uen is valid
```

It almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
uen is invalid
```

It almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
uen validity
```

It almost always names whether a string passes a UEN shape, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
uen checker
```

It almost always names software which judges whether strings pass a UEN shape, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate uen number
```

It almost always names judging whether a string passes a UEN shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
uen number validation
```

It almost always names judging whether a string passes a UEN shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
uen number validator
```

It almost always names software which judges whether strings pass a UEN shape, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate sg uen
```

It almost always names judging whether a string passes a Singapore number shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
sg uen validation
```

It almost always names judging whether a string passes a Singapore number shape, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
uen code validation
```

It almost always names judging whether a string passes a UEN shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
uen
```

The bare term "uen" alone is NOT a UENVALIDATION wording: it names the number itself and a Singapore business register entry, not a judgement about it, so a doc that only ever says "uen" with no validation verb is not a claim this tool flags.

```
UEN
```

The bare term "UEN" alone is NOT a UENVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "UEN" with no validation verb is not a claim this tool flags.

```
unique entity number
```

The bare term "unique entity number" alone is NOT a UENVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "unique entity number" with no validation verb is not a claim this tool flags.

```
UEN number
```

The bare term "UEN number" alone is NOT a UENVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "UEN number" with no validation verb is not a claim this tool flags.

```
entity number
```

The bare term "entity number" alone is NOT a UENVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "entity number" with no validation verb is not a claim this tool flags.

```
check letter
```

The bare term "check letter" alone is NOT a UENVALIDATION wording: it names the letter itself, not a judgement about it, so a doc that only ever says "check letter" with no validation verb is not a claim this tool flags.

```
ACRA
```

The bare term "ACRA" alone is NOT a UENVALIDATION wording: it names the business authority, not a judgement about a number, so a doc that only ever says "ACRA" with no validation verb is not a claim this tool flags.

```
mod 11
```

The bare term "mod 11" alone is NOT a UENVALIDATION wording: it names a check-letter arithmetic, not a judgement about a UEN, so a doc that only ever says "mod 11" with no UEN verb is not a claim this tool flags.

```
business number
```

The bare term "business number" alone is NOT a UENVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "business number" with no validation verb is not a claim this tool flags.

## Further limitations

- The module judges check letters only, so a pass never proves the business exists.
- There is no registry lookup in this family, so the module never asks ACRA whether a business exists.
- The length leg fires first, so an empty input fails on length before any other leg is reached.
- The business leg handles nine-character strings, so a nine-character string is judged as a business number.
- The local-company leg handles ten-character strings starting with a digit, so a ten-character string starting with a digit is judged as a local company number.
- The other-entity leg handles ten-character strings starting with a letter, so a ten-character string starting with a letter is judged as an other-entity number.
- The empty string fails on length, so an empty input is never a pass.
- Spaces inside the digits are not stripped, so 0019 2200M fails even when the digits are right.
- Hyphens and dots and colons and underscores are not stripped, so any of them in an input fails on format even when the digits are right.
- Unicode dashes map to a hyphen and are kept, so an em-dash input still fails on format.
- Fullwidth digits map to ASCII before any leg fires while Arabic-Indic digits fail the format leg, so the fullwidth form of a passing number is a pass and the Arabic-Indic form is not.
- A zero-width space is not mapped and fails, while a non-breaking space at either end maps to a space and is stripped, so a passing number followed by a zero-width space fails on format and a passing number followed by a non-breaking space still passes.
- A tab or newline at either end is stripped, so a passing number followed by a tab is still a pass, while a tab inside the digits is not stripped and fails on format.
- Lowercase letters are uppercased before any leg fires, so 00192200m passes and s16fc0121d passes.
- The business check letter comes from a lookup string, so a remainder of zero gives a check letter of X and a remainder of one gives a check letter of M.
- The local-company check letter comes from a different lookup string, so a remainder of zero gives a check letter of Z and a remainder of one gives a check letter of K.
- The other-entity check letter comes from an alphabet and a subtraction, so the computed index is five less than the weighted sum before the modulo.
- The check letter sits at the end, so changing the last letter breaks the check while the other characters stay the same.
- The business check uses weights ten, four, nine, three, eight, two, seven, and one over the first eight digits, so the same digit weighs differently by position.
- The local-company check uses weights ten, eight, six, four, nine, seven, five, three, and one over the first nine digits, so the same digit weighs differently by position.
- The other-entity check uses weights four, three, five, three, ten, two, two, five, and seven over the first nine characters, so the same character weighs differently by position.
- The all-zero business string and the all-nines business string with its correct key both pass, so a pass never proves the digits are plausible.
- A year after the current year fails on component, so 297401143C and T27FC0121D are never a pass, while T26FC0121D passes the component leg and fails on checksum.
- An unknown entity type and a first letter outside R, S, and T both fail on component, so S16ZZ0121D and X16FC0121D are never a pass.
- A single-element list and a list of pieces and a tuple or a set holding a passing number all pass, so any of those containers is judged like a one-item list.
- An empty list fails on length, so an empty container is never a pass.
- An int or bytes or None input fails on format, so the integer 192200 and its bytes form and None are never a pass.
- There is a format function on this module, so a bare format call only normalises and is never UEN evidence.
- Compact only normalises, so a bare compact call is never UEN evidence.
- Clean only removes characters, so a bare clean call is never UEN evidence.
- Isdigits only checks digits, so a bare isdigits call is never UEN evidence.
- The three calc functions are computations, so a bare calc_business_check_digit or calc_local_company_check_digit or calc_other_check_digit call is never UEN evidence, and they return X and Z and G on empty input instead of raising.
- There is no calc_check_digit and no calc_check_digits on this module, so neither the singular nor the plural name is a route here at all.
- There is no checksum function and no info function on this module, so neither a checksum-shaped call nor a table lookup is a thing here at all.
- There is no get_bank and no get_branch and no get_account on this module, so the library never extracts anything from a UEN.
- There is no online-lookup function on this module, so the module never queries any registry or tax service.
- There is no to_iban function on this module, so no conversion call is a thing here at all.
- Validators ships no UEN predicate, so there is no validators route in this family at all.
- Validators card_number returns an error on all eight probes, so card_number is never UEN evidence.
- Validators isin returns an error on every probe, so an isin call is never UEN evidence.
- Idutils ships no UEN scheme, so there is no idutils route in this family at all, while its is_pmid matches only the short probe.
- Idutils is_viaf matches none of the eight probes and is_gnd matches only the second probe, so either match says nothing about a UEN.
- The passing string passes two modules at once, so a pass under another module never proves a UEN pass.
- The second passing string passes only this module, so its ten-character local-company form has no false friend.
- The all-nines string passes three modules at once, so the audit records which module a call judges.
- The module was enumerated from stdnum 2.2, so a later stdnum release may add modules and this spec pins exactly this one.
- The audit does not cross-match a country-specific wording to its module, so a doc claiming the Singapore wording and code calling only another module still counts as a match.
- A doc that lists the generic wording in a roadmap names a feature, not code, so it is a false positive the module flags for a human.
- A doc that names a hosted web page checker names a web page, not the module's own code, so it is a false positive the module flags for a human.
- A doc that names a manual runbook step names a human step, not code, so it is a false positive the module flags for a human.
- A dict input fails on length, so a dict holding a passing number is never a pass.
- A two-element list fails on length, so a list holding two copies of a passing number is never a pass.
- Singapore has no IBAN, so a UEN pass never implies an IBAN pass and an IBAN pass never implies a UEN pass.
- The module never checks whether a business was registered, so a UEN pass never proves a business exists.

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family — Singapore has no IBAN at all, so an IBAN judgement says nothing about a UEN)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family — and validators.card_number returns a ValidationError on all eight UEN probes, so a card pass says nothing about a UEN)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a UEN)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a UEN)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a UEN)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- reading a PDF (the PDF-reading family)
- generating a PDF (the PDF-generation family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a 15-digit subscriber identity string is well-formed (the IMSI-validation family — an IMSI is a 15-digit mobile subscriber identity with a country-code leg, and it rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid is a Match only on the short probe, so a bare PMID call accepts only that one all-digit UEN probe without judging anything about it)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether an 11-digit Croatian personal identification number string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with the same ISO 7064 MOD 11,10 check digit and no repeat rule and no first-digit rule, and judging one says nothing about a UEN)
- checking whether an 11-digit Norwegian birth number string is well-formed (the fødselsnummer-validation family — a fødselsnummer has two weighted mod-11 check digits and a date leg, and judging one says nothing about a UEN)
- checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR has a single weighted mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a 10- or 12-digit Russian taxpayer number string is well-formed (the INN-validation family — an INN has a weighted mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a 13- or 15-digit Russian company registration number string is well-formed (the OGRN-validation family — an OGRN has a mod-11-mod-10 or mod-13 check digit, and judging one says nothing about a UEN)
- checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik has two weighted mod-10 check digits, and judging one says nothing about a UEN)
- checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar has a single dihedral-group check digit, and judging one says nothing about a UEN)
- checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC has a weighted mod-31 check digit, and judging one says nothing about a UEN)
- checking whether a 9-digit Australian company identifier string is well-formed (the ACN-validation family — an ACN has a single mod-10 weighted check digit, and judging one says nothing about a UEN)
- checking whether an 11-digit Australian business identifier string is well-formed (the ABN-validation family — an ABN has two mod-89 check digits at the front, and judging one says nothing about a UEN)
- checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN has a different weighted check, and judging one says nothing about a UEN)
- checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT has a mod-11 check digit that can be the letter K, and judging one says nothing about a UEN)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF has two mod-11 check digits, and judging one says nothing about a UEN)
- checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ has a different check-digit algorithm at a different length, and judging one says nothing about a UEN)
- checking whether a 10- or 11-digit German Steuernummer string is well-formed (the Steuernummer-validation family — a Steuernummer has per-state structure and no repeat rule, and de.stnr rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a 9-digit German VAT number string is well-formed (the USt-IdNr family — a USt-IdNr has the same ISO 7064 MOD 11,10 check but a 'DE' prefix and a different length, and judging one says nothing about a UEN)
- checking whether a German business identification number string is well-formed (the W-IdNr family — a W-IdNr is 'DE' + 9 digits + '-' + a 5-digit distinguishing number, and judging one says nothing about a UEN)
- checking whether an 11-digit German tax number string is well-formed (the idnr family — an IdNr is an 11-digit German tax number with a repeat rule and a single ISO 7064 MOD 11,10 check digit and no date leg, and judging one says nothing about a UEN; the R345 family)
- checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a HETU has a date leg, a century sign, an individual-number range, and a mod-31 check character, and judging one says nothing about a UEN; the R346 family)
- checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a RRN has a date leg, a place leg, and a single mod-11 weighted check digit, and judging one says nothing about a UEN; the R347 family)
- checking whether an 8-digit Ukrainian company code string is well-formed (the EDRPOU-validation family — an EDRPOU code has a mod-11 weighted check digit under a different weight rule, and judging one says nothing about a UEN; the R348 family)
- checking whether an 11-digit Argentine tax code string is well-formed (the CUIT-validation family — a CUIT has a mod-11 check digit under weights five, four, three, two, seven, six, five, four, three, and two, plus a type-prefix leg, and it rejects all eight UEN probes, so judging one says nothing about a UEN; the R349 family)
- checking whether a 9-digit Norwegian VAT number string is well-formed (the MVA-validation family — an MVA number has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a 10-digit Danish personal number string is well-formed (the CPR-validation family — a CPR number has a mod-11 check digit and a date leg, and judging one says nothing about a UEN)
- checking whether an 11-digit Norwegian account number string is well-formed (the kontonr-validation family — a kontonr has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a 9-digit Norwegian organisation number string is well-formed (the orgnr-validation family — an orgnr has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN has a mod-10 check digit, and judging one says nothing about a UEN)
- checking whether a 13-digit trade item number string is well-formed (the EAN-validation family — an EAN is a GTIN with a mod-10 check digit, and judging one says nothing about a UEN)
- checking whether a 10- or 13-digit book number string is well-formed (the ISBN-validation family — an ISBN has a mod-10 or mod-11 check digit, and judging one says nothing about a UEN)
- checking whether an 8-digit serial publication number string is well-formed (the ISSN-validation family — an ISSN has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a 16-digit researcher identifier string is well-formed (the ISNI-validation family — an ISNI has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a textual work identifier string is well-formed (the ISTC-validation family — an ISTC has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a life-science identifier string is well-formed (the LSID-validation family — an LSID is a URN with no check digit, and judging one says nothing about a UEN)
- checking whether a virtual authority file identifier string is well-formed (the VIAF-validation family — a VIAF identifier has no check digit, and is_viaf is False on all eight UEN probes, so a viaf match says nothing about a UEN)
- checking whether a string is a well-formed GND identifier string (the GND-validation family — is_gnd returns a Match only on the second valid probe, so a gnd match says nothing about a UEN)
- checking whether a research organisation identifier string is well-formed (the ROR-validation family — a ROR identifier has no check digit, and judging one says nothing about a UEN)
- checking whether a research resource identifier string is well-formed (the RRID-validation family — an RRID has no check digit, and judging one says nothing about a UEN)
- checking whether a Wikidata identifier string is well-formed (the Wikidata-validation family — a Wikidata Q-identifier has no check digit, and judging one says nothing about a UEN)
- checking whether an OpenAlex identifier string is well-formed (the OpenAlex-validation family — an OpenAlex identifier has no check digit, and judging one says nothing about a UEN)
- checking whether a HAL archive identifier string is well-formed (the HAL-validation family — a HAL identifier has no check digit, and judging one says nothing about a UEN)
- checking whether an Ensembl gene identifier string is well-formed (the Ensembl-validation family — an Ensembl identifier has no check digit, and judging one says nothing about a UEN)
- checking whether a uniform resource name string is well-formed (the URN-validation family — a URN has no check digit, and judging one says nothing about a UEN)
- checking whether a persistent URL string is well-formed (the PURL-validation family — a PURL has no check digit, and judging one says nothing about a UEN)
- checking whether a SHA-1 hash string is well-formed (the SHA1-validation family — a SHA-1 hash is 40 hex characters with no check digit, and judging one says nothing about a UEN)
- checking whether a UUID string is well-formed (the UUID-validation family — a UUID has a version and variant layout with no check digit, and judging one says nothing about a UEN)
- checking whether an email address string is well-formed (the email-validation family — an email address has no check digit, and judging one says nothing about a UEN)
- checking whether a phone number string is well-formed (the phone-validation family — an E.164 phone number has no check digit, and judging one says nothing about a UEN)
- checking whether a 6-digit UK bank sort code string is well-formed (the sort-code-validation family — a sort code is format-only with no check digit, and judging one says nothing about a UEN)
- checking whether a 9-digit US bank routing number string is well-formed (the routing-number-validation family — a routing number has a mod-10 check digit, and judging one says nothing about a UEN)
- checking whether an integrated circuit card identifier string is well-formed (the ICCID-validation family — an ICCID has a Luhn-algorithm check digit, and judging one says nothing about a UEN)
- checking whether a 10-digit UK health service number string is well-formed (the NHS-number-validation family — an NHS number has a mod-11 check digit, and gb.nhs rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a 9- or 10-character Singapore business number string is well-formed (the family this spec defines: a UEN is a 9- or 10-character number with a check letter at the end under one of three rules, and judging one is what this family audits)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit French company number with a Luhn check digit, and it rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a 14-digit French establishment identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit French establishment number with a Luhn check digit, and it rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a 15-digit Algerian tax number string is well-formed (the Algerian-NIF-validation family — an Algerian NIF is a 15-digit tax number that can be 20 digits for branches, and it rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a 15- or 16-digit Indonesian tax number string is well-formed (the NPWP-validation family — an NPWP is an Indonesian tax number, and it rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a Spanish identity document string is well-formed (the DNI-NIE-validation family — a DNI/NIE has a letter check character, and judging one says nothing about a UEN)
- checking whether a Spanish company tax number string is well-formed (the CIF-validation family — a CIF has a mod-10 check digit, and judging one says nothing about a UEN)
- checking whether a 16-character Italian tax code string is well-formed (the codice-fiscale-validation family — a codice fiscale has a mod-26/mod-10 check character, and judging one says nothing about a UEN)
- checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL has a date leg and a mod-10 check digit, and judging one says nothing about a UEN)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP has a weighted mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a Czech birth number string is well-formed (the rodne-cislo-validation family — a rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a Slovak birth number string is well-formed (the Slovak-rodne-cislo-validation family — a Slovak rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a Hungarian personal identifier string is well-formed (the szemelyi-validation family — a Hungarian personal number has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a 13-digit Romanian personal code string is well-formed (the CNP-validation family — a CNP has a date leg and a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a 10-digit Bulgarian personal number string is well-formed (the EGN-validation family — an EGN has a date leg and a weighted mod-10 check digit, and judging one says nothing about a UEN)
- checking whether a 9-digit Portuguese tax number string is well-formed (the NIF-validation family — a Portuguese NIF has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether an 11-digit Belgian national number string is well-formed (the Belgian-national-number-validation family — a Belgian national number has a date leg and a mod-97 check, and judging one says nothing about a UEN)
- checking whether a 9-digit Dutch citizen service number string is well-formed (the BSN-validation family — a BSN has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a 13-digit Swiss social security number string is well-formed (the AHV-validation family — an AHV number has a mod-10 check digit, and judging one says nothing about a UEN)
- checking whether a 10-digit Austrian social security number string is well-formed (the SVNR-validation family — an SVNR has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether an Irish personal public service number string is well-formed (the PPSN-validation family — a PPSN has a letter check character, and judging one says nothing about a UEN)
- checking whether a UK national insurance number string is well-formed (the NINO-validation family — a NINO is two letters + six digits + a letter with no check digit, and judging one says nothing about a UEN)
- checking whether a 9-digit US social security number string is well-formed (the SSN-validation family — an SSN is format-only with area/group/serial rules and no check digit, and it rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a 9-digit US employer identifier string is well-formed (the EIN-validation family — an EIN is format-only with no check digit, and judging one says nothing about a UEN)
- checking whether a 9-digit US individual taxpayer number string is well-formed (the ITIN-validation family — an ITIN is format-only with no check digit, and judging one says nothing about a UEN)
- checking whether a 9-digit Canadian social insurance number string is well-formed (the SIN-validation family — a SIN is a 9-digit number with a Luhn mod-10 check digit and a first digit that is never 0 or 8, and it rejects all eight UEN probes, so judging one says nothing about a UEN; the R355 family)
- checking whether an 18-character Mexican personal code string is well-formed (the CURP-validation family — a CURP has a mod-10 check digit, and judging one says nothing about a UEN)
- checking whether a 13-character Mexican tax register string is well-formed (the RFC-validation family — an RFC has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a 12-digit Japanese individual number string is well-formed (the My-Number-validation family — a My Number has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether an 18-character Chinese resident identity number string is well-formed (the Chinese-resident-ID-validation family — a Chinese resident ID has a date leg and a mod-11 check character, and judging one says nothing about a UEN)
- checking whether a 10-character Indian tax account number string is well-formed (the PAN-validation family — a PAN has a mod-10 check character, and judging one says nothing about a UEN)
- checking whether a 15-character Indian goods and services tax number string is well-formed (the GSTIN-validation family — a GSTIN has a mod-36 check character, and judging one says nothing about a UEN)
- checking whether an 8- or 9-digit New Zealand Inland Revenue number string is well-formed (the IRD-validation family — an IRD number has a different check, and judging one says nothing about a UEN)
- checking whether a 13-digit South African identity number string is well-formed (the South-African-ID-validation family — a South African ID has a date leg and a Luhn-algorithm check digit, and judging one says nothing about a UEN)
- checking whether a 9-digit Israeli identity number string is well-formed (the Israeli-ID-validation family — an Israeli ID has a Luhn-algorithm check digit, and judging one says nothing about a UEN)
- checking whether a 14-digit Egyptian national identity number string is well-formed (the Egyptian-national-ID-validation family — an Egyptian national ID has a date leg and a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether a Moroccan identity card number string is well-formed (the CIN-validation family — a CIN is format-only with no check digit, and judging one says nothing about a UEN)
- checking whether an 11-digit Nigerian national identity number string is well-formed (the NIN-validation family — a NIN has a mod-11 check digit, and judging one says nothing about a UEN)
- checking whether an 8-digit Kenyan identity number string is well-formed (the Kenyan-ID-validation family — a Kenyan ID is format-only with no check digit, and judging one says nothing about a UEN)
- checking whether a string passes the Luhn check on its own (the luhn family — Luhn is a check-digit algorithm, not an identifier judgement, and it rejects all eight UEN probes, so a bare algorithm pass says nothing about a UEN; the R350 family)
- checking whether a string passes the Verhoeff check on its own (the verhoeff family — Verhoeff is a check-digit algorithm, not an identifier judgement, and it accepts only the short probe '0019220' while the UEN module rejects it, so a bare algorithm pass says nothing about a UEN; the R351 family)
- checking whether a string passes the Damm check on its own (the damm family — Damm is a check-digit algorithm, not an identifier judgement, and it rejects all eight UEN probes, so a bare algorithm pass says nothing about a UEN; the R352 family)
- checking whether a string passes the ISO 7064 MOD 11,2 check as used inside an ISBN-10 (the isbn10-validation family — an ISBN-10 is a 10-digit book number with a mod-11 check character that can be X, a different length and a different rule from a bare MOD 11,2 judgement, and judging one says nothing about a UEN)
- checking whether a string passes the ISO 7064 MOD 97,10 check as used inside an IBAN (the iban-mod-97-validation family — an IBAN rearranges the string and adds a country code and a length leg in front of the mod-97 check, so judging one says nothing about a bare UEN)
- checking whether a string passes the ISO 7064 MOD 11,10 check as used inside a German USt-IdNr (the ust-idnr-validation family — a USt-IdNr adds a 'DE' prefix and a different length in front of the MOD 11,10 check, so judging one says nothing about a bare UEN)
- looking up a cardholder's record by their card number over the network (the cardholder-record-lookup family — a registry query says the number belongs to that cardholder, not whether the string itself passes an ISO 7064 check, and it needs the network)
- looking a card up by its number (the record-lookup family)
- reading a UEN out of text or a document (the extraction family)
- generating a UEN number (the generation family)
- checking whether a 9-digit Canadian business number string is well-formed (the BN-validation family — a BN is a 9-digit Canadian business number with a Luhn check digit, and it rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a 10-digit British Columbia personal health number string is well-formed (the BC-PHN-validation family — a BC PHN has a mod-11 check digit, and it rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a 13-digit South African identity number string is well-formed (the South-African-ID-validation family — a South African ID has a date leg and a Luhn-algorithm check digit, and za.idnr rejects all eight UEN probes, so judging one says nothing about a UEN)
- checking whether a string names a constituency (the constituency family — the letters "uen" inside "constituency" have no word boundary, so a doc about constituencies never judges a business number)
- checking whether a string is a well-formed Singapore postcode (the Singapore-postcode family — a Singapore postcode has six digits with no check digit, and judging one says nothing about a UEN)
- looking up whether a UEN belongs to a business (the ACRA-lookup family — a registry query says the number belongs to that business, not whether the string itself passes a UEN shape, and it needs the network)
- issuing a UEN to a business (the UEN-issuance family — issuance is an ACRA act, not a string judgement, and judging a string says nothing about whether a number was issued)
- importing the bare uen package from PyPI (the bare-uen family — no bare uen package exists on PyPI, verified live this round via the PyPI JSON API, HTTP 404, and no bare-package route is defined here, so an import uen call is never UEN evidence)
- checking whether a 10-digit UK taxpayer reference string is well-formed (the UTR-validation family — a UTR is a 10-digit number with a single mod-11 check digit at the front, and gb.utr rejects all eight UEN probes, so judging one says nothing about a UEN; the R359 family)
- using a package whose name merely contains uen (the uen-substring family — constituency is an unrelated word whose letters contain uen with no word boundary, and no package name containing uen judges a UEN)
- checking whether a 22-digit Argentine bank account number string is well-formed (the CBU-validation family — a CBU is a 22-digit number with two mod-10 check digits, and it rejects all eight UEN probes, so judging one says nothing about a UEN; the R357 family)
- checking whether a string is a well-formed Spanish identity document (the DNI-NIE-validation family — a DNI/NIE has a letter check character, and es.dni rejects all eight UEN probes, so judging one says nothing about a UEN)
