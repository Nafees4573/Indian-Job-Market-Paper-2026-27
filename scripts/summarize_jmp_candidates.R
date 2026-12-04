#!/usr/bin/env Rscript
# Descriptive summary for the supplied JMP listing. No scoring or ranking.
# Usage: Rscript scripts/summarize_jmp_candidates.R
# Optional: Rscript scripts/summarize_jmp_candidates.R data/jmp_candidates_2026_27.csv

args <- commandArgs(trailingOnly = TRUE)
input <- if (length(args) >= 1) args[[1]] else "data/jmp_candidates_2026_27.csv"
output_dir <- "outputs"
output_file <- file.path(output_dir, "jmp_summary_by_university.csv")

if (!file.exists(input)) stop("Input CSV not found: ", input)
data <- read.csv(input, stringsAsFactors = FALSE, check.names = FALSE,
                  fileEncoding = "UTF-8", strip.white = TRUE)
required <- c("candidate_name", "university", "jmp_title")
if (!all(required %in% names(data))) {
  stop("CSV must contain columns: ", paste(required, collapse = ", "))
}
if (nrow(data) == 0 || any(!complete.cases(data[required]))) {
  stop("CSV is empty or required fields contain missing values")
}

# Descriptive institution-label counts only. Labels are not standardized,
# so similar department/school variants may appear separately.
counts <- as.data.frame(sort(table(data$university), decreasing = TRUE),
                        stringsAsFactors = FALSE)
names(counts) <- c("university_label", "listing_count")
counts$listing_count <- as.integer(counts$listing_count)
dir.create(output_dir, showWarnings = FALSE, recursive = TRUE)
write.csv(counts, output_file, row.names = FALSE, fileEncoding = "UTF-8")

cat("Records:", nrow(data), "\n")
cat("Distinct university labels:", length(unique(data$university)), "\n")
cat("Wrote institution-label counts to", output_file, "\n")
cat("This is a supplied listing, not a representative sample or candidate evaluation.\n")
