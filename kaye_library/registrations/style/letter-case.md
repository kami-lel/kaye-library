## Letter Case

### Letter Case Snake Case

lowercase words joined by underscores, eg: `total_price`






#### {description}

Names the Snake Case convention: lowercase words joined by underscores.

#### {when_to_use}

Requests naming or converting to snake case: "snake_case", "lowercase with underscores", or a name like `total_price`.













### Letter Case Kebab Case

lowercase words joined by hyphens, eg: `total-price`

- space: replace w/ `-`, eg: user account -> `user-account`
- number: keep as written, eg: version 2 draft -> `version-2-draft`
- other symbol: replace w/ `_`, eg: read/write mode -> `read_write-mode`





#### {description}

Names the Kebab Case convention: lowercase words joined by hyphens.

#### {when_to_use}

Requests naming or converting to kebab case: "kebab-case", "lowercase with hyphens", or a name like `total-price`.













### Letter Case Pascal Case

each word capitalized, no separators, eg: `TotalPrice`

- space: remove, eg: user account -> `UserAccount`
- number: keep as written, eg: version 2 draft -> `Version2Draft`
- letter case: keep a word's other capitals, eg: new API client ->
  `NewAPIClient`
- other symbol: replace w/ `_`, eg: read/write mode -> `Read_WriteMode`





#### {description}

Names the Pascal Case convention: each word capitalized, no separators.

#### {when_to_use}

Requests naming or converting to Pascal case: "PascalCase", "capitalize every word, no spaces", or a name like `TotalPrice`.













### Letter Case Camel Case

each word capitalized, no separators, but first word stays lowercase

eg: `TotalPrice`





#### {description}

Names the Camel Case convention: first word lowercase, later words capitalized, no separators.

#### {when_to_use}

Requests naming or converting to camel case: "camelCase", or a name like `totalPrice`.













### Letter Case All Caps

uppercase words joined by underscores, eg: `TOTAL_PRICE`





#### {description}

Names the All Caps convention: uppercase words joined by underscores.

#### {when_to_use}

Requests naming or converting to all caps: "ALL_CAPS", "SCREAMING_SNAKE", constant naming, or a name like `TOTAL_PRICE`.













### Letter Case Title Case

- capitalize major words: nouns, pronouns, verbs, adjectives, adverbs, numerals
- lowercase minor words: articles, coordinating conjunctions, prepositions, and the infinitive to
- keep proper nouns, acronyms, and brand styling as written (New York, NASA, iPhone)





#### {description}

Names the Title Case convention: major words capitalized, minor words lowercase.

#### {when_to_use}

for document titles and section headings













### Letter Case Commentary Case

- begin 1st sentence with a lowercase letter; use standard sentence capitalization for the 2nd and subsequent sentences
- use [*Title Case*](#letter-case-title-case) for a few important words within a sentence
- the last sentence should not end with punctuation

example:

```
# this initializes the Variable
# check the Config. Validate the Filepath with the Tool. Process final result
```





#### {description}

Names the Commentary Case convention: lowercase opening, standard capitalization after, no final punctuation.

#### {when_to_use}

for list items, table cell content, code comment
