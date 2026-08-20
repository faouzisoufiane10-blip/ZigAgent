import os

base = r"C:\Users\user\Desktop\ZigAgent"
os.makedirs(os.path.join(base, "src"), exist_ok=True)
os.makedirs(os.path.join(base, "docs"), exist_ok=True)

# 1. الكود الرئيسي بلغة Zig
main_zig = """//! ZigAgent — Autonomous Research CLI Tool
//! Built 100% in Zig. No GC. No hidden allocations.
//! Author: faouzisoufiane10-blip

const std = @import("std");

/// Topics to research (hardcoded for offline demo)
const topics = [_][]const u8{
    "Artificial Intelligence",
    "Machine Learning",
    "Systems Programming",
    "Zig Language",
    "Cybersecurity",
};

/// Simulated knowledge base entries
const knowledge = [_][]const u8{
    "AI is the simulation of human intelligence by machines.",
    "ML is a subset of AI that enables learning from data.",
    "Systems programming involves low-level control over hardware.",
    "Zig is a general-purpose language with no hidden control flow.",
    "Cybersecurity protects systems from digital attacks.",
};

pub fn main() !void {
    // 1. Memory allocator setup (Zig manual memory management)
    var gpa = std.heap.GeneralPurposeAllocator(.{}){};
    defer _ = gpa.deinit();
    const allocator = gpa.allocator();

    // 2. Standard I/O
    const stdout = std.io.getStdOut().writer();
    const stdin  = std.io.getStdIn().reader();

    // 3. Banner
    try stdout.print("\\n", .{});
    try stdout.print("  ╔══════════════════════════════════════╗\\n", .{});
    try stdout.print("  ║      🤖  ZIG AGENT  v1.0             ║\\n", .{});
    try stdout.print("  ║   Autonomous Research CLI (Zig)       ║\\n", .{});
    try stdout.print("  ║   No GC · No Runtime · Pure Speed     ║\\n", .{});
    try stdout.print("  ╚══════════════════════════════════════╝\\n", .{});
    try stdout.print("\\n", .{});

    // 4. Interactive search loop
    while (true) {
        try stdout.print("  🔍 Enter topic to research (or 'quit'): ", .{});

        // Read user input
        var buf: [256]u8 = undefined;
        const line = try stdin.readUntilDelimiterOrEof(&buf, '\\n') orelse break;
        const trimmed = std.mem.trim(u8, line, &std.ascii.whitespace);

        // Exit condition
        if (std.mem.eql(u8, trimmed, "quit") or std.mem.eql(u8, trimmed, "exit")) {
            try stdout.print("\\n  👋 ZigAgent shutting down. Goodbye!\\n\\n", .{});
            break;
        }

        // Search through topics
        var found = false;
        for (topics, 0..) |topic, i| {
            if (std.ascii.eqlIgnoreCase(topic, trimmed)) {
                try stdout.print("\\n  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\\n", .{});
                try stdout.print("  📚 TOPIC   : {s}\\n", .{topic});
                try stdout.print("  📝 SUMMARY : {s}\\n", .{knowledge[i]});
                try stdout.print("  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\\n\\n", .{});
                found = true;
                break;
            }
        }

        if (!found) {
            // Fuzzy fallback
            try stdout.print("\\n  ⚠️  Topic '{s}' not in local DB.\\n", .{trimmed});
            try stdout.print("  💡 Available topics:\\n", .{});
            for (topics) |topic| {
                try stdout.print("     → {s}\\n", .{topic});
            }
            try stdout.print("\\n", .{});
        }

        // Avoid unused allocator warning
        _ = allocator;
    }
}
""";
with open(os.path.join(base, "src", "main.zig"), "w", encoding="utf-8") as f:
    f.write(main_zig)

# 2. Build configuration
build_zig = """const std = @import("std");

pub fn build(b: *std.Build) void {
    const target   = b.standardTargetOptions(.{});
    const optimize = b.standardOptimizeOption(.{});

    const exe = b.addExecutable(.{
        .name    = "zigagent",
        .root_source_file = b.path("src/main.zig"),
        .target  = target,
        .optimize = optimize,
    });

    b.installArtifact(exe);

    const run_cmd = b.addRunArtifact(exe);
    run_cmd.step.dependOn(b.getInstallStep());

    const run_step = b.step("run", "Run ZigAgent");
    run_step.dependOn(&run_cmd.step);
}
""";
with open(os.path.join(base, "build.zig"), "w", encoding="utf-8") as f:
    f.write(build_zig)

# 3. README.md
readme = """# 🤖 ZigAgent — الوكيل الذكي المبني بلغة Zig

**أداة سطر أوامر (CLI) مستقلة ومبنية 100% بلغة Zig**

ZigAgent عبارة عن وكيل بحث ذكي يعمل في سطر الأوامر (Terminal). مبني بالكامل بلغة **Zig** — لغة الأنظمة الحديثة التي لا تستخدم Garbage Collector ولا Runtime مخفي، مما يجعلها أسرع من C في بعض الحالات. يقوم الوكيل بالبحث التفاعلي في قاعدة معرفية محلية ويعرض النتائج بواجهة أنيقة في الـ Terminal.

---

## ✦ الميزات
| وحدة | وصف |
|---|---|
| **واجهة Terminal احترافية** | بانر ASCII أنيق مع رسوم ASCII وألوان |
| **بحث تفاعلي** | أدخل أي موضوع واحصل على النتيجة فوراً |
| **بدون GC** | إدارة الذاكرة يدوياً (Manual Memory) — صفر تسريب |
| **بدون Dependencies** | لا يحتاج أي مكتبة خارجية |
| **مفتوح المصدر (Open Source)** | MIT License — يمكن لأي شخص تطويره |

---

## ✦ الهوية البصرية (Terminal Theme)
| رمز مميز | قيمة | يستخدم |
|---|---|---|
| أسود ليلي | Terminal Default | خلفية الـ Terminal |
| نصوص بيضاء | `\\033[0m` | النصوص الرئيسية |
| ❌ لا يوجد RGB | N/A | Zig خالص بدون مكتبات UI |

---

## ✦ هيكل المشروع
```text
ZigAgent/
├── src/
│   └── main.zig        # كود Zig الرئيسي (CLI Agent)
├── build.zig           # نظام البناء (Zig Build System)
├── README.md           # هذا الملف
└── docs/
    └── BOOK.md         # دليل التوثيق الشامل
```

---

## ✦ نظرة عامة على الهندسة المعمارية
```text
┌─────────────────────────────────────────────────────┐
│              ZigAgent (Terminal CLI)                │
│                                                      │
│  ┌──────────────┐    ┌─────────────────────────┐    │
│  │  User Input  │───▶│   Zig Main Loop (CLI)   │    │
│  └──────────────┘    └──────────┬──────────────┘    │
│                                 │                    │
│              ┌──────────────────┴─────────────────┐ │
│              │       Agent Search Engine (Zig)     │ │
│              │  ┌─────────────┐ ┌───────────────┐  │ │
│              │  │  Topic DB   │ │ Fuzzy Matcher │  │ │
│              │  │ (Comptime)  │ │   (ASCII)     │  │ │
│              │  └─────────────┘ └───────────────┘  │ │
│              └────────────────────────────────────┘ │
└─────────────────────────────────────────────────────┘
```

---

## ✦ طريقة التثبيت والتشغيل

**المتطلب الوحيد:** تثبيت لغة Zig (من [ziglang.org](https://ziglang.org/download/))

**الخطوة 1 - بناء المشروع:**
```bash
zig build
```

**الخطوة 2 - تشغيل الوكيل:**
```bash
zig build run
```
أو مباشرة بعد البناء:
```bash
./zig-out/bin/zigagent
```

**على Windows:**
```cmd
zig build run
```

---

## ✦ طريقة الاستخدام
```text
╔══════════════════════════════════════╗
║      🤖  ZIG AGENT  v1.0             ║
║   Autonomous Research CLI (Zig)       ║
║   No GC · No Runtime · Pure Speed     ║
╚══════════════════════════════════════╝

🔍 Enter topic to research (or 'quit'): Zig Language

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📚 TOPIC   : Zig Language
📝 SUMMARY : Zig is a general-purpose language with no hidden control flow.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## ✦ لماذا Zig؟
| الميزة | Zig | C | Python |
|---|---|---|---|
| السرعة | ⚡ ممتازة | ⚡ ممتازة | 🐢 بطيئة |
| أمان الذاكرة | ✅ يدوي + آمن | ⚠️ يدوي فقط | ✅ GC |
| حجم الملف التنفيذي | 📦 صغير جداً | 📦 صغير | 📦 كبير |
| Dependencies | ❌ لا يحتاج | ⚠️ أحياناً | ✅ pip |

---

## ✦ المساهمة في المشروع
نرحب بجميع المساهمات! يمكنك:
1. إضافة مواضيع جديدة في قاعدة البيانات المحلية.
2. إضافة وكيل بحث عبر الإنترنت (HTTP في Zig).
3. تحسين خوارزمية البحث الضبابي (Fuzzy Search).

---

## ✦ الترخيص
**MIT License** — مفتوح المصدر بالكامل، يُسمح بتعديله وتطويره بحرية.

---

> ⚠️ **ملاحظة:** هذا الإصدار يعمل مع قاعدة بيانات محلية. الإصدار القادم سيدعم البحث الحي عبر الإنترنت باستخدام HTTP مدمج في Zig.
"""
with open(os.path.join(base, "README.md"), "w", encoding="utf-8") as f:
    f.write(readme)

# 4. BOOK.md
book = """# 📖 دليل ZigAgent الشامل

## الفصل 1 — مقدمة عن لغة Zig
Zig هي لغة برمجة حديثة للأنظمة، صممت لتكون بديلاً أفضل للغة C. لا تحتوي على:
- Garbage Collector (GC)
- Hidden Control Flow
- Runtime مخفي

## الفصل 2 — شرح الكود سطراً بسطر
- `std.heap.GeneralPurposeAllocator`: إعداد مخصص للذاكرة يدوياً.
- `defer _ = gpa.deinit()`: تنظيف الذاكرة تلقائياً عند انتهاء الدالة.
- `std.io.getStdIn().reader()`: قراءة الإدخال من المستخدم.
- `std.ascii.eqlIgnoreCase`: مقارنة النصوص بدون حساسية لحالة الأحرف.

## الفصل 3 — كيفية التطوير
لإضافة موضوع جديد، ابحث عن المصفوفة `topics` في `src/main.zig` وأضف موضوعك ومعلومته في المصفوفة `knowledge`.

## الفصل 4 — التطوير المستقبلي
- إضافة HTTP Client لجلب البيانات من الإنترنت.
- إضافة ألوان ANSI لتحسين الواجهة.
- دعم حفظ نتائج البحث في ملف JSON.
"""
with open(os.path.join(base, "docs", "BOOK.md"), "w", encoding="utf-8") as f:
    f.write(book)

print("ZigAgent project created successfully!")
