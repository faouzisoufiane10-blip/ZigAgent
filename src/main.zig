//! ZigAgent — Autonomous Research CLI Tool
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
    try stdout.print("\n", .{});
    try stdout.print("  ╔══════════════════════════════════════╗\n", .{});
    try stdout.print("  ║      🤖  ZIG AGENT  v1.0             ║\n", .{});
    try stdout.print("  ║   Autonomous Research CLI (Zig)       ║\n", .{});
    try stdout.print("  ║   No GC · No Runtime · Pure Speed     ║\n", .{});
    try stdout.print("  ╚══════════════════════════════════════╝\n", .{});
    try stdout.print("\n", .{});

    // 4. Interactive search loop
    while (true) {
        try stdout.print("  🔍 Enter topic to research (or 'quit'): ", .{});

        // Read user input
        var buf: [256]u8 = undefined;
        const line = try stdin.readUntilDelimiterOrEof(&buf, '\n') orelse break;
        const trimmed = std.mem.trim(u8, line, &std.ascii.whitespace);

        // Exit condition
        if (std.mem.eql(u8, trimmed, "quit") or std.mem.eql(u8, trimmed, "exit")) {
            try stdout.print("\n  👋 ZigAgent shutting down. Goodbye!\n\n", .{});
            break;
        }

        // Search through topics
        var found = false;
        for (topics, 0..) |topic, i| {
            if (std.ascii.eqlIgnoreCase(topic, trimmed)) {
                try stdout.print("\n  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n", .{});
                try stdout.print("  📚 TOPIC   : {s}\n", .{topic});
                try stdout.print("  📝 SUMMARY : {s}\n", .{knowledge[i]});
                try stdout.print("  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n", .{});
                found = true;
                break;
            }
        }

        if (!found) {
            // Fuzzy fallback
            try stdout.print("\n  ⚠️  Topic '{s}' not in local DB.\n", .{trimmed});
            try stdout.print("  💡 Available topics:\n", .{});
            for (topics) |topic| {
                try stdout.print("     → {s}\n", .{topic});
            }
            try stdout.print("\n", .{});
        }

        // Avoid unused allocator warning
        _ = allocator;
    }
}
