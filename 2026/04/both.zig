// 0.18.0-dev.1385+f20d3fbca
const std = @import("std");
const Io = std.Io;
const File = Io.File;
const Allocator = std.mem.Allocator;

pub fn main(init: std.process.Init) !void {
    var buffer_in: [4096]u8 = undefined;
    var buffer_out: [4096]u8 = undefined;

    var standard_input: File.Reader = File.stdin().reader(init.io, &buffer_in);
    const in: *Io.Reader = &standard_input.interface;
    var standard_output: File.Writer = File.stdout().writer(init.io, &buffer_out);
    const out: *Io.Writer = &standard_output.interface;
    defer out.flush() catch {};

    const before: Io.Clock.Timestamp = .now(init.io, .awake);
    const part1, const part2 = try day04(init.gpa, in);
    const duration = before.untilNow(init.io).raw;

    try out.print("{}\n{}\n", .{ part1, part2 });
    std.log.info("Time taken: {f}", .{duration});
}

const StringBuilder = std.array_list.Managed(u8);

fn day04(alloc: Allocator, input: *Io.Reader) !struct { u64, u64 } {
    var result: u64 = 0;
    var concat: StringBuilder = try .initCapacity(alloc, 8192 * 4);
    defer concat.deinit();
    var buffer: StringBuilder = try .initCapacity(alloc, 2048);
    defer buffer.deinit();

    while (try input.takeDelimiter('\n')) |line| {
        // A provable minimum is to count the number of distinct colors,
        // but it takes more time to measure it than to bruteforce small values
        // so we hard-code 1 instead of using numberOfDistinctColors(line)
        result += try sizeOfSmallestPattern(&buffer, line);
        try concat.appendSlice(line);
    }
    // longest of substrings' pattern is a trivial provable minimum
    // but doesn't change much
    return .{ result, try sizeOfSmallestPattern(&buffer, concat.items) };
}

fn sizeOfSmallestPattern(buffer: *StringBuilder, barcode: []const u8) !u16 {
    var result: u16 = 1;

    while (true) {
        defer buffer.clearRetainingCapacity();
        if (isPatternSizeValid(barcode, try buffer.addManyAsSlice(result)))
            break;
        result += 1;
    }
    return result;
}

fn isPatternSizeValid(barcode: []const u8, buffer: []u8) bool {
    var iterator = std.mem.window(u8, barcode[buffer.len..], buffer.len, buffer.len);

    @memcpy(buffer, barcode[0..buffer.len]);
    while (iterator.next()) |chunk| {
        for (chunk, buffer[0..chunk.len]) |c, *p| {
            if (c == '?')
                continue;
            if (p.* == '?') {
                p.* = c;
            } else if (p.* != c) {
                return false;
            }
        }
    }
    return true;
}

// Unused: It's faster not to bother estimating a minimum

const Color = enum(u8) {
    red = 'r',
    orange = 'o',
    yellow = 'y',
    green = 'g',
    blue = 'b',
    violet = 'v',
};

fn numberOfDistinctColors(barcode: []const u8) u8 {
    var set: std.EnumSet(Color) = .empty;

    for (barcode) |c| {
        if (c != '?')
            set.insert(@fromBackingInt(c));
    }
    return @intCast(set.count());
}
