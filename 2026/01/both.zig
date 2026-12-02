// 0.18.0-dev.1374+ee68fbe0c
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

    //const before: Io.Clock.Timestamp = .now(init.io, .awake);
    const part1, const part2 = try day01(init.gpa, in);
    //const duration = before.untilNow(init.io).raw;

    try out.print("{}\n{}\n", .{ part1, part2 });
    //std.log.info("Time taken: {f}", .{duration});
}

const Id = u10;
const IdHistogram = std.AutoHashMapUnmanaged(Id, u8);

fn day01(alloc: Allocator, input: *Io.Reader) !struct { u64, u64 } {
    //const t0: std.Io.Timestamp = .now(io, .awake);

    var histogram: IdHistogram = .empty;
    defer histogram.deinit(alloc);
    try histogram.ensureTotalCapacity(alloc, 2048);

    //const t1: std.Io.Timestamp = .now(io, .awake);

    while (try input.takeDelimiter('\n')) |line| {
        const number = try std.fmt.parseInt(u10, line, 10);

        (try histogram.getOrPutValue(alloc, number, 0)).value_ptr.* += 1;
    }

    //const t2: std.Io.Timestamp = .now(io, .awake);

    var ids: std.ArrayList(Id) = try .initCapacity(alloc, histogram.count());
    defer ids.deinit(alloc);
    var iter = histogram.iterator();
    while (iter.next()) |entry| {
        ids.appendAssumeCapacity(entry.key_ptr.*);
    }

    //const t3: std.Io.Timestamp = .now(io, .awake);

    std.sort.pdq(u10, ids.items, histogram, lessThan);

    var part1: u32 = ids.items[ids.items.len - 1];
    part1 *= ids.items[ids.items.len - 2];
    part1 *= ids.items[ids.items.len - 3];
    var part2: u32 = ids.items[0];
    part2 *= ids.items[1];
    part2 *= ids.items[2];

    //const t4: std.Io.Timestamp = .now(io, .awake);

    // std.log.info("allocate hasmap        : {f}", .{t0.durationTo(t1)});
    // std.log.info("parse & count          : {f}", .{t1.durationTo(t2)});
    // std.log.info("alloc list & copy keys : {f}", .{t2.durationTo(t3)});
    // std.log.info("sort & compute         : {f}", .{t3.durationTo(t4)});
    // std.log.info("total                  : {f}", .{t0.durationTo(t4)});

    return .{ part1, part2 };
}

fn lessThan(histogram: IdHistogram, a: Id, b: Id) bool {
    return histogram.get(a).? < histogram.get(b).?;
}
