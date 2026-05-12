$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$docxSource = Join-Path (Split-Path -Parent (Split-Path -Parent $root)) 'reports\docx'
$repoRoot = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $root))
$docsRoot = Join-Path $repoRoot 'docs'

$folders = @(
    '01-PEPTIDE-VENDORS\01-TGpeptide',
    '01-PEPTIDE-VENDORS\02-QYAOBIO',
    '01-PEPTIDE-VENDORS\03-GenScript',
    '02-ANALYTICAL-LABS\01-ChemPartner',
    '02-ANALYTICAL-LABS\02-Medicilon'
)

foreach ($folder in $folders) {
    New-Item -ItemType Directory -Force -Path (Join-Path $root $folder) | Out-Null
}

$obsolete = @(
    '01-PEPTIDE-VENDORS\01-TGpeptide\03-TZ-PDBSN-REFERENCE-STANDARD-ORDER.docx',
    '01-PEPTIDE-VENDORS\01-TGpeptide\04-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE.docx',
    '01-PEPTIDE-VENDORS\02-QYAOBIO\03-TZ-PDBSN-REFERENCE-STANDARD-ORDER.docx',
    '01-PEPTIDE-VENDORS\02-QYAOBIO\04-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE.docx',
    '01-PEPTIDE-VENDORS\03-GenScript\03-TZ-PDBSN-REFERENCE-STANDARD-ORDER.docx',
    '01-PEPTIDE-VENDORS\03-GenScript\04-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE.docx',
    '02-ANALYTICAL-LABS\01-ChemPartner\03-TZ-LIPOLONG-PDBSN-ANALYTICAL-COMPARISON.docx',
    '02-ANALYTICAL-LABS\01-ChemPartner\04-PDBSN-LIPOLONG-INVESTIGATION.docx',
    '02-ANALYTICAL-LABS\01-ChemPartner\05-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE.docx',
    '02-ANALYTICAL-LABS\02-Medicilon\03-TZ-LIPOLONG-PDBSN-ANALYTICAL-COMPARISON.docx',
    '02-ANALYTICAL-LABS\02-Medicilon\04-PDBSN-LIPOLONG-INVESTIGATION.docx',
    '02-ANALYTICAL-LABS\02-Medicilon\05-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE.docx'
)

foreach ($item in $obsolete) {
    $path = Join-Path $root $item
    if (Test-Path -LiteralPath $path) {
        Remove-Item -LiteralPath $path -Force
    }
}

$copies = @(
    @{ From = 'rfq-pdbsn-custom-peptide-en.docx'; To = '01-PEPTIDE-VENDORS\01-TGpeptide\02-RFQ-PDBSN-CUSTOM-PEPTIDE-EN.docx' },
    @{ From = 'rfq-pdbsn-custom-peptide-ru.docx'; To = '01-PEPTIDE-VENDORS\01-TGpeptide\03-RFQ-PDBSN-CUSTOM-PEPTIDE-RU.docx' },
    @{ From = 'tz-pdbsn-reference-standard-order.docx'; To = '01-PEPTIDE-VENDORS\01-TGpeptide\05-TZ-PDBSN-REFERENCE-STANDARD-ORDER-RU.docx' },
    @{ From = 'pdbsn-in-lipolong-feasibility-note.docx'; To = '01-PEPTIDE-VENDORS\01-TGpeptide\07-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE-RU.docx' },
    @{ From = 'rfq-pdbsn-custom-peptide-en.docx'; To = '01-PEPTIDE-VENDORS\02-QYAOBIO\02-RFQ-PDBSN-CUSTOM-PEPTIDE-EN.docx' },
    @{ From = 'rfq-pdbsn-custom-peptide-ru.docx'; To = '01-PEPTIDE-VENDORS\02-QYAOBIO\03-RFQ-PDBSN-CUSTOM-PEPTIDE-RU.docx' },
    @{ From = 'tz-pdbsn-reference-standard-order.docx'; To = '01-PEPTIDE-VENDORS\02-QYAOBIO\05-TZ-PDBSN-REFERENCE-STANDARD-ORDER-RU.docx' },
    @{ From = 'pdbsn-in-lipolong-feasibility-note.docx'; To = '01-PEPTIDE-VENDORS\02-QYAOBIO\07-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE-RU.docx' },
    @{ From = 'rfq-pdbsn-custom-peptide-en.docx'; To = '01-PEPTIDE-VENDORS\03-GenScript\02-RFQ-PDBSN-CUSTOM-PEPTIDE-EN.docx' },
    @{ From = 'rfq-pdbsn-custom-peptide-ru.docx'; To = '01-PEPTIDE-VENDORS\03-GenScript\03-RFQ-PDBSN-CUSTOM-PEPTIDE-RU.docx' },
    @{ From = 'tz-pdbsn-reference-standard-order.docx'; To = '01-PEPTIDE-VENDORS\03-GenScript\05-TZ-PDBSN-REFERENCE-STANDARD-ORDER-RU.docx' },
    @{ From = 'pdbsn-in-lipolong-feasibility-note.docx'; To = '01-PEPTIDE-VENDORS\03-GenScript\07-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE-RU.docx' },
    @{ From = 'rfq-lipolong-pdbsn-analysis-en.docx'; To = '02-ANALYTICAL-LABS\01-ChemPartner\02-RFQ-LIPOLONG-PDBSN-ANALYSIS-EN.docx' },
    @{ From = 'rfq-lipolong-pdbsn-analysis-ru.docx'; To = '02-ANALYTICAL-LABS\01-ChemPartner\03-RFQ-LIPOLONG-PDBSN-ANALYSIS-RU.docx' },
    @{ From = 'tz-lipolong-pdbsn-analytical-comparison.docx'; To = '02-ANALYTICAL-LABS\01-ChemPartner\05-TZ-LIPOLONG-PDBSN-ANALYTICAL-COMPARISON-RU.docx' },
    @{ From = 'pdbsn-lipolong-investigation.docx'; To = '02-ANALYTICAL-LABS\01-ChemPartner\07-PDBSN-LIPOLONG-INVESTIGATION-RU.docx' },
    @{ From = 'pdbsn-in-lipolong-feasibility-note.docx'; To = '02-ANALYTICAL-LABS\01-ChemPartner\09-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE-RU.docx' },
    @{ From = 'rfq-lipolong-pdbsn-analysis-en.docx'; To = '02-ANALYTICAL-LABS\02-Medicilon\02-RFQ-LIPOLONG-PDBSN-ANALYSIS-EN.docx' },
    @{ From = 'rfq-lipolong-pdbsn-analysis-ru.docx'; To = '02-ANALYTICAL-LABS\02-Medicilon\03-RFQ-LIPOLONG-PDBSN-ANALYSIS-RU.docx' },
    @{ From = 'tz-lipolong-pdbsn-analytical-comparison.docx'; To = '02-ANALYTICAL-LABS\02-Medicilon\05-TZ-LIPOLONG-PDBSN-ANALYTICAL-COMPARISON-RU.docx' },
    @{ From = 'pdbsn-lipolong-investigation.docx'; To = '02-ANALYTICAL-LABS\02-Medicilon\07-PDBSN-LIPOLONG-INVESTIGATION-RU.docx' },
    @{ From = 'pdbsn-in-lipolong-feasibility-note.docx'; To = '02-ANALYTICAL-LABS\02-Medicilon\09-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE-RU.docx' }
)

foreach ($item in $copies) {
    Copy-Item -LiteralPath (Join-Path $docxSource $item.From) -Destination (Join-Path $root $item.To) -Force
}

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

function Save-TextAsDocx {
    param(
        [string]$SourceTxt,
        [string]$TargetDocx
    )

    $doc = $word.Documents.Add()
    $doc.Content.Text = [System.IO.File]::ReadAllText($SourceTxt)
    $doc.SaveAs([ref]$TargetDocx, [ref]16)
    $doc.Close()
}

function Save-MarkdownAsDocx {
    param(
        [string]$SourceMd,
        [string]$TargetDocx
    )

    $doc = $word.Documents.Add()
    $doc.Content.Text = [System.IO.File]::ReadAllText($SourceMd)
    $doc.SaveAs([ref]$TargetDocx, [ref]16)
    $doc.Close()
}

$textDocs = @(
    @{ From = '00-SEND-ORDER-RU.txt'; To = '00-SEND-ORDER-RU.docx' },
    @{ From = '00-SENDER-PROFILE-EN.txt'; To = '00-SENDER-PROFILE-EN.docx' },
    @{ From = '01-PEPTIDE-VENDORS\01-TGpeptide\01-EMAIL-BODY-TGpeptide-EN.txt'; To = '01-PEPTIDE-VENDORS\01-TGpeptide\01-EMAIL-BODY-TGpeptide-EN.docx' },
    @{ From = '01-PEPTIDE-VENDORS\02-QYAOBIO\01-EMAIL-BODY-QYAOBIO-EN.txt'; To = '01-PEPTIDE-VENDORS\02-QYAOBIO\01-EMAIL-BODY-QYAOBIO-EN.docx' },
    @{ From = '01-PEPTIDE-VENDORS\03-GenScript\01-EMAIL-BODY-GenScript-EN.txt'; To = '01-PEPTIDE-VENDORS\03-GenScript\01-EMAIL-BODY-GenScript-EN.docx' },
    @{ From = '02-ANALYTICAL-LABS\01-ChemPartner\01-EMAIL-BODY-ChemPartner-EN.txt'; To = '02-ANALYTICAL-LABS\01-ChemPartner\01-EMAIL-BODY-ChemPartner-EN.docx' },
    @{ From = '02-ANALYTICAL-LABS\02-Medicilon\01-EMAIL-BODY-Medicilon-EN.txt'; To = '02-ANALYTICAL-LABS\02-Medicilon\01-EMAIL-BODY-Medicilon-EN.docx' }
)

foreach ($item in $textDocs) {
    Save-TextAsDocx -SourceTxt (Join-Path $root $item.From) -TargetDocx (Join-Path $root $item.To)
}

$markdownDocs = @(
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\04-briefs\tz-pdbsn-reference-standard-order-en.md'; To = '01-PEPTIDE-VENDORS\01-TGpeptide\04-TZ-PDBSN-REFERENCE-STANDARD-ORDER-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\02-feasibility\pdbsn-in-lipolong-feasibility-note-en.md'; To = '01-PEPTIDE-VENDORS\01-TGpeptide\06-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\04-briefs\tz-pdbsn-reference-standard-order-en.md'; To = '01-PEPTIDE-VENDORS\02-QYAOBIO\04-TZ-PDBSN-REFERENCE-STANDARD-ORDER-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\02-feasibility\pdbsn-in-lipolong-feasibility-note-en.md'; To = '01-PEPTIDE-VENDORS\02-QYAOBIO\06-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\04-briefs\tz-pdbsn-reference-standard-order-en.md'; To = '01-PEPTIDE-VENDORS\03-GenScript\04-TZ-PDBSN-REFERENCE-STANDARD-ORDER-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\02-feasibility\pdbsn-in-lipolong-feasibility-note-en.md'; To = '01-PEPTIDE-VENDORS\03-GenScript\06-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\04-briefs\tz-lipolong-pdbsn-analytical-comparison-en.md'; To = '02-ANALYTICAL-LABS\01-ChemPartner\04-TZ-LIPOLONG-PDBSN-ANALYTICAL-COMPARISON-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\01-charter\pdbsn-lipolong-investigation-en.md'; To = '02-ANALYTICAL-LABS\01-ChemPartner\06-PDBSN-LIPOLONG-INVESTIGATION-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\02-feasibility\pdbsn-in-lipolong-feasibility-note-en.md'; To = '02-ANALYTICAL-LABS\01-ChemPartner\08-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\04-briefs\tz-lipolong-pdbsn-analytical-comparison-en.md'; To = '02-ANALYTICAL-LABS\02-Medicilon\04-TZ-LIPOLONG-PDBSN-ANALYTICAL-COMPARISON-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\01-charter\pdbsn-lipolong-investigation-en.md'; To = '02-ANALYTICAL-LABS\02-Medicilon\06-PDBSN-LIPOLONG-INVESTIGATION-EN.docx' },
    @{ From = Join-Path $docsRoot '12-pdbsn-peptide\02-feasibility\pdbsn-in-lipolong-feasibility-note-en.md'; To = '02-ANALYTICAL-LABS\02-Medicilon\08-PDBSN-IN-LIPOLONG-FEASIBILITY-NOTE-EN.docx' }
)

foreach ($item in $markdownDocs) {
    Save-MarkdownAsDocx -SourceMd $item.From -TargetDocx (Join-Path $root $item.To)
}

$word.Quit()
