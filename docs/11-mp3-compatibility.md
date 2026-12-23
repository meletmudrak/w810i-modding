# MP3 compatibility

The following is summarized from the notes of `semp3fixer`, a tool written by sdardouchi for OperationSE. It was not tested separately for this repo.

- MP3 is the common format on Sony Ericsson Walkman phones
- Tags should be ID3v2.3
- Cover art should be a YUV420 JPEG of at most 500x500
- The description field of the `APIC` tag should be left empty
- Unnecessary `COMM`, `TXXX` and `WXXX` tags should be removed
- The Walkman 2.0 parser expects at least one `COMM` tag; without it the cover doesn't show
