# Quickstart: Load Ecology & Conservation Open Resources in R (Base R, zero extra packages)
# Switch `base` to the GitHub raw URL when running outside a local clone:
# base <- "https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/data"

base <- "data"

grants      <- read.csv(file.path(base, "grants.csv"), fileEncoding = "UTF-8-BOM", stringsAsFactors = FALSE)
journals    <- read.csv(file.path(base, "journals.csv"), fileEncoding = "UTF-8-BOM", stringsAsFactors = FALSE)
cfps        <- read.csv(file.path(base, "journal-cfps.csv"), fileEncoding = "UTF-8-BOM", stringsAsFactors = FALSE)
conferences <- read.csv(file.path(base, "conferences.csv"), fileEncoding = "UTF-8-BOM", stringsAsFactors = FALSE)
glossary    <- read.csv(file.path(base, "glossary", "glossary.csv"), fileEncoding = "UTF-8-BOM", stringsAsFactors = FALSE)

cat(sprintf(
  "Loaded: %d grants | %d journals (%d open CFPs) | %d conferences | %d glossary senses\n",
  nrow(grants), nrow(journals), nrow(cfps), nrow(conferences), nrow(glossary)
))

# Example 1: Find double-blind journals with a $0 publishing route
db_zero <- subset(journals, review_model == "double" & zero_fee_path == "true",
                  select = c("name_en", "oa_mode", "guidelines_url"))
print(head(db_zero, 10))

# Example 2: Look up red-flag EN->ZH mistranslations in the canonical glossary
rf_hits <- subset(glossary, grepl("基石物种|实现生态位|生态利基", forbidden_zh),
                  select = c("sense_id", "en_us", "zh_pref", "forbidden_zh"))
print(rf_hits)
