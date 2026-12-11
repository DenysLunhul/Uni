import Foundation
import PDFKit

let args = CommandLine.arguments
guard args.count >= 3, let document = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    FileHandle.standardError.write("swift claude/tools/pdf_to_md.swift <in.pdf> <out.md> [заголовок]\n".data(using: .utf8)!)
    exit(1)
}

let source = URL(fileURLWithPath: args[1]).lastPathComponent
let title = args.count > 3 ? args[3] : source
let today = ISO8601DateFormatter.string(from: Date(), timeZone: .current, formatOptions: [.withFullDate])

var lines = [
    "# \(title) — сирий текст",
    "",
    "Автоматично витягнуто з `\(source)` · \(today)",
    "",
    "> Це **дослівний текст** для швидкого пошуку — не конспект. Формули можуть бути спотворені,",
    "> за точним записом — у сам PDF.",
    "",
    "---",
    "",
]

var pagesWithoutText: [Int] = []
for index in 0..<document.pageCount {
    let text = (document.page(at: index)?.string ?? "").trimmingCharacters(in: .whitespacesAndNewlines)
    guard !text.isEmpty else {
        pagesWithoutText.append(index + 1)
        continue
    }
    lines.append("## Сторінка \(index + 1)")
    lines.append("")
    lines.append(text)
    lines.append("")
}

if !pagesWithoutText.isEmpty {
    lines.append("> Сторінки без текстового шару (скан або картинка): \(pagesWithoutText.map(String.init).joined(separator: ", "))")
    lines.append("")
}

try lines.joined(separator: "\n").write(toFile: args[2], atomically: true, encoding: .utf8)
print("сторінок: \(document.pageCount), без тексту: \(pagesWithoutText.count)")
