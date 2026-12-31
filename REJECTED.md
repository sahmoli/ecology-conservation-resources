# Rejected Approaches

## Full rewrite of all module files in the baseline commit

Rejected because it would mix schema migration, content edits, and website parity changes in one irreversible diff. Native files remain intact until a lossless migration with record-level review is available.

## Treating automated extraction as human approval

Rejected because the current curation note explicitly says entries were not exhaustively reviewed line by line. `automated_checked` and `human_reviewed` remain separate states.

## Using the live website as the release source

Rejected because page counts and update dates are derived and currently drift across modules. The release manifest and checksums remain the release identity.

## Marking missing rights as open permission

Rejected because an empty or unknown rights state is not a license grant. The canonical schema requires an explicit rights status.
