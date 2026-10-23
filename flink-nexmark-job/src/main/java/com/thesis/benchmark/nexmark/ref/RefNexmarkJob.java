package com.thesis.benchmark.nexmark.ref;

import com.thesis.benchmark.GraphConfig;
import org.apache.beam.sdk.nexmark.model.Auction;
import org.apache.beam.sdk.nexmark.model.Bid;
import org.apache.beam.sdk.nexmark.model.Person;
import org.apache.flink.api.common.eventtime.WatermarkStrategy;
import org.apache.flink.api.common.functions.AggregateFunction;
import org.apache.flink.api.common.functions.JoinFunction;
import org.apache.flink.api.common.state.ListState;
import org.apache.flink.api.common.state.ListStateDescriptor;
import org.apache.flink.api.common.state.StateTtlConfig;
import org.apache.flink.api.common.state.ValueState;
import org.apache.flink.api.common.state.ValueStateDescriptor;
import org.apache.flink.api.common.typeinfo.TypeHint;
import org.apache.flink.api.common.typeinfo.TypeInformation;
import org.apache.flink.api.java.functions.KeySelector;
import org.apache.flink.api.java.tuple.Tuple3;
import org.apache.flink.api.java.tuple.Tuple4;
import org.apache.flink.api.java.tuple.Tuple5;
import org.apache.flink.streaming.api.datastream.DataStream;
import org.apache.flink.streaming.api.datastream.DataStreamSink;
import org.apache.flink.streaming.api.datastream.SingleOutputStreamOperator;
import org.apache.flink.streaming.api.environment.StreamExecutionEnvironment;
import org.apache.flink.streaming.api.functions.KeyedProcessFunction;
import org.apache.flink.streaming.api.functions.co.KeyedCoProcessFunction;
import org.apache.flink.streaming.api.functions.windowing.ProcessWindowFunction;
import org.apache.flink.streaming.api.functions.sink.legacy.RichSinkFunction;
import org.apache.flink.streaming.api.windowing.assigners.EventTimeSessionWindows;
import org.apache.flink.streaming.api.windowing.assigners.SlidingEventTimeWindows;
import org.apache.flink.streaming.api.windowing.assigners.TumblingEventTimeWindows;
import org.apache.flink.streaming.api.windowing.windows.TimeWindow;
import org.apache.flink.util.Collector;

import java.time.Duration;

/**
 * Nexmark on the REFERENCE event generator.
 *
 * <p>Same positional argument contract as {@link com.thesis.benchmark.nexmark.NexmarkRealJob},
 * so the harness switches to it by setting JOB_CLASS and nothing else:
 *
 * <pre>
 *   0: rate (events/s, total across the streams this query uses)
 *   1: durationSec        5: distribution        8: query
 *   2: parallelism        6: heavyParallelism    9: zipfAlpha (unused here)
 *   3: window (unused)    7: maxEventAgeMs (unused here)   10: hotAuctionPool (unused here)
 *   4: cpuLoad (unused)                          11: slot sharing mode
 * </pre>
 *
 * <p>Args 9 and 10 shape the project's own generator and have no counterpart here:
 * skew and hot-pool size are properties of Beam's {@code NexmarkConfiguration}, and
 * overriding them from the command line would be a second, undocumented generator
 * configuration sitting beside the reference one. They are accepted and ignored so
 * the argument positions stay compatible.
 *
 * <p><b>Why this exists rather than another branch inside NexmarkRealJob.</b> That
 * job builds one tagged stream and filters it per query; this one has a source per
 * event type, which is how the reference implementation is organised and what lets
 * the join see full-rate inputs instead of the 8% that survived the filters.
 */
public class RefNexmarkJob {

    private static GraphConfig.SlotSharingMode slotSharing = GraphConfig.SlotSharingMode.SHARED;
    /** The rate profile every source of the query follows (CONSTANT unless DIST says otherwise). */
    private static String querySchedule = "CONSTANT";

    public static void main(String[] args) throws Exception {
        if (args.length < 9) {
            System.err.println("Usage: RefNexmarkJob <rate> <duration> <parallelism> <window>"
                    + " <cpuLoad> <distribution> <heavyPar> <maxEventAgeMs> <query>"
                    + " [zipfAlpha] [hotPool] [slotSharing]");
            System.exit(2);
        }
        final int rate = Integer.parseInt(args[0]);
        final int durationSec = Integer.parseInt(args[1]);
        final int parallelism = Integer.parseInt(args[2]);
        final String dist = args[5];
        final int heavyPar = Integer.parseInt(args[6]);
        final long maxEventAgeMs = Long.parseLong(args[7]);
        final String query = args[8].toLowerCase();
        slotSharing = args.length > 11 && !args[11].isEmpty()
                ? GraphConfig.SlotSharingMode.valueOf(args[11].toUpperCase())
                : GraphConfig.SlotSharingMode.SHARED;

        // CONSTANT, STEPS:<seconds>:<rate>,... or SINE:<period s>:<min>,<max> (2026-10-11, see
        // NexmarkEpochs.Schedule). Anything
        // else is still refused rather than run as a constant load under a label that says
        // otherwise: every campaign records the distribution it asked for.
        NexmarkEpochs.Schedule.parse(dist, rate, 1);
        querySchedule = dist;

        System.out.println("==========================================");
        System.out.println("  NEXMARK (reference generator) — query=" + query);
        System.out.println("==========================================");
        System.out.println("  rate=" + rate + " ev/s  duration=" + durationSec + "s");
        System.out.println("  parallelism=" + parallelism + "  heavyPar=" + heavyPar);
        System.out.println("  slot sharing=" + slotSharing
                + "  maxEventAge=" + maxEventAgeMs + "ms"
                + (maxEventAgeMs > 0 ? " (descarta en vez de encolar)" : " (sin descarte)"));

        final StreamExecutionEnvironment env = StreamExecutionEnvironment.getExecutionEnvironment();
        env.setParallelism(parallelism);
        // Without this Flink's default chaining collapses most Nexmark queries into a
        // single vertex, leaving nothing to place — CAPSys disables it for the same
        // reason (EuroSys'25 §6.1).
        env.disableOperatorChaining();

        if ("q8".equals(query)) {
            runQ8(env, rate, durationSec, heavyPar, maxEventAgeMs);
        } else if ("q5".equals(query)) {
            runQ5(env, rate, durationSec, heavyPar, maxEventAgeMs, q5Window(args[3]));
        } else if ("q3".equals(query)) {
            runQ3(env, rate, durationSec, heavyPar, maxEventAgeMs, q3StateTtlSec());
        } else if ("q6".equals(query)) {
            runQ6(env, rate, durationSec, heavyPar, maxEventAgeMs);
        } else if ("q11".equals(query)) {
            runQ11(env, rate, durationSec, heavyPar, maxEventAgeMs, q11Gap(args[3]));
        } else {
            throw new IllegalArgumentException(
                    "only q3, q5, q6, q8 and q11 are ported to the reference sources so far, got " + query);
        }

        env.execute("nexmark-ref-" + query + " rate=" + rate + " par=" + parallelism
                + " share=" + slotSharing);
    }

    /** Assigns an operator to its slot sharing group; see GraphConfig.SlotSharingMode. */
    private static <T> SingleOutputStreamOperator<T> g(
            SingleOutputStreamOperator<T> op, String stage, String vertex) {
        switch (slotSharing) {
            case PER_STAGE:    return op.slotSharingGroup(stage);
            case PER_OPERATOR: return op.slotSharingGroup(vertex);
            default:           return op;
        }
    }

    // ================================================================
    //   Q8 — Monitor New Users
    //     Persons who joined AND opened an auction inside the same
    //     10-second tumbling window, joined on person.id == auction.seller.
    // ================================================================
    private static void runQ8(StreamExecutionEnvironment env, int rate, int durationSec,
                              int heavyPar, long maxEventAgeMs) {
        // THE RATE SPLIT IS THE CANONICAL PROPORTION, not an arbitrary one. Nexmark
        // generates persons, auctions and bids at 1:3:46; this query consumes no bids,
        // so of the traffic it does consume, one part in four is a person. DS2's port
        // hardcodes 30k persons and 50k auctions, which is neither the canonical ratio
        // nor tied to a requested rate — fine for their purposes, wrong for a campaign
        // whose operating point is a calibrated events/second figure.
        final int personRate = Math.max(1, rate / 4);
        // EXACTLY three auctions per person (2026-09-18): both sources walk Beam's shared event
        // sequence at the same epoch rate, one person and three auctions per epoch, so the two
        // rates must be in Beam's 1:3 proportion to the unit. `rate - personRate` drifted off it
        // whenever the rate was not a multiple of four, and a drifting epoch rate is exactly
        // how the two sources used to fall out of step. The total is rounded down to 4x.
        final int auctionRate = 3 * personRate;

        final DataStream<Person> persons = g(env
                .addSource(new RefPersonSource(personRate, durationSec, maxEventAgeMs, querySchedule, rate))
                .name("person-source").uid("person-source"), "person", "person-source")
                .assignTimestampsAndWatermarks(
                        WatermarkStrategy.<Person>forBoundedOutOfOrderness(Duration.ofSeconds(2))
                                .withTimestampAssigner((p, ts) -> p.dateTime.getMillis()))
                .name("person-watermarks").uid("person-watermarks");

        final DataStream<Auction> auctions = g(env
                .addSource(new RefAuctionSource(auctionRate, durationSec, maxEventAgeMs, querySchedule, rate))
                .name("auction-source").uid("auction-source"), "auction", "auction-source")
                .assignTimestampsAndWatermarks(
                        WatermarkStrategy.<Auction>forBoundedOutOfOrderness(Duration.ofSeconds(2))
                                .withTimestampAssigner((a, ts) -> a.dateTime.getMillis()))
                .name("auction-watermarks").uid("auction-watermarks");

        // JoinedStreams.WithWindow.apply() is declared to return DataStream<T> while the
        // runtime object is a SingleOutputStreamOperator<T>; the cast is what recovers
        // setParallelism/name/uid. The TypeInformation goes inside apply() because the
        // lambda erases the generic and a trailing .returns() will not compile.
        // The fourth field is when the pair could first exist — the later of the two inputs'
        // generation times — so the sink can measure per-record latency (see LatencyMeter).
        @SuppressWarnings("unchecked")
        final SingleOutputStreamOperator<Tuple4<Long, String, Long, Long>> newUsers =
                (SingleOutputStreamOperator<Tuple4<Long, String, Long, Long>>) persons
                        .join(auctions)
                        .where((KeySelector<Person, Long>) p -> p.id)
                        .equalTo((KeySelector<Auction, Long>) a -> a.seller)
                        .window(TumblingEventTimeWindows.of(Duration.ofSeconds(10)))
                        .apply((JoinFunction<Person, Auction, Tuple4<Long, String, Long, Long>>)
                                        (p, a) -> Tuple4.of(p.id, p.name, a.reserve,
                                                Math.max(p.dateTime.getMillis(), a.dateTime.getMillis())),
                                org.apache.flink.api.common.typeinfo.TypeInformation.of(
                                        new org.apache.flink.api.common.typeinfo.TypeHint<
                                                Tuple4<Long, String, Long, Long>>() {}));

        // The operator the whole exercise is about: state- and memory-bound rather than
        // CPU-bound, so the machine that suits it is not the one a scalar load model
        // would pick. Its RocksDB budget is the managed memory of whichever slot it
        // lands on — 96 MB on `fast`, 32 MB on `slow`.
        g(newUsers.setParallelism(heavyPar).name("new-users-join").uid("new-users-join"),
                "join", "new-users-join");

        final DataStreamSink<Tuple4<Long, String, Long, Long>> sink = newUsers
                .addSink(new NewUsersSink()).name("q8-sink").uid("q8-sink");
        if (slotSharing != GraphConfig.SlotSharingMode.SHARED) {
            sink.slotSharingGroup("snk");
        }
    }

    // ================================================================
    //   Q3 — Local Item Suggestion
    //     Sellers from OR, ID or CA joined with their auctions in
    //     category 10, on person.id == auction.seller. Not windowed:
    //     a person is kept for maxAuctionsWaitingTime (Beam default
    //     600 s) waiting for auctions, and an auction that arrives
    //     before its seller waits for the same time.
    // ================================================================
    //
    // WHY Q3 (2026-10-04). The generalisation test needs an operator whose STATE reaches the
    // disk, and Q5's incremental count did not: its pilot ran the count on the capped-disk
    // machine and on the healthy one at the same 60000 rec/s with no difference, because a
    // counter per auction is rewritten in RocksDB's memtable and almost never flushed. Q3 keeps
    // whole person records for ten minutes — about 230 bytes each, half of all persons — which
    // is state that has to be written out. Its operator is still a different one from Q8's:
    // a keyed two-input process function with expiry timers instead of a windowed join.
    //
    // Same graph shape as Q8 under PER_STAGE sharing: persons (source + filter), auctions
    // (source + filter), join, sink — eight slices at parallelism 2.
    static final java.util.Set<String> Q3_STATES = java.util.Set.of("OR", "ID", "CA");
    static final long Q3_CATEGORY = 10L;

    /**
     * How long a person or an auction waits for its match, seconds: 60 unless Q3_STATE_TTL_SEC
     * overrides it.
     *
     * <p>NOT BEAM'S 600 (2026-10-21). With Beam's maxAuctionsWaitingTime, Q3 at 20000 ev/s held
     * 1.7 GB of state: a checkpoint took 373 s, and since the adaptive scheduler rescales on the
     * next completed checkpoint and then restores, every rescale or replan cost ~9 min — over the
     * 300 s the drivers wait, and most of a 10-min measurement window. Q3 then measures state
     * migration, not placement. 60 s is the same move as Q5's window (CAPSys' 60 min / 1 min,
     * run as 60 s / 1 s): the query's time scale brought to the testbed's, here to keep state size
     * over disk bandwidth closer to an SSD cluster's than to fast's capped 5 MB/s. The operator is
     * the same stateful incremental join; only how long an unmatched record waits changes.
     */
    static long q3StateTtlSec() {
        final String env = System.getenv("Q3_STATE_TTL_SEC");
        if (env != null && !env.isEmpty()) {
            return Long.parseLong(env);
        }
        return 60L;
    }

    private static void runQ3(StreamExecutionEnvironment env, int rate, int durationSec,
                              int heavyPar, long maxEventAgeMs, long ttlSec) {
        System.out.println("  q3: estado de cada persona/subasta pendiente expira a los " + ttlSec + " s");
        // Same canonical 1:3 split as Q8, and for the same reason (see runQ8).
        final int personRate = Math.max(1, rate / 4);
        final int auctionRate = 3 * personRate;

        final DataStream<Person> sellers = g(env
                .addSource(new RefPersonSource(personRate, durationSec, maxEventAgeMs, querySchedule, rate))
                .name("person-source").uid("person-source"), "person", "person-source")
                .filter(p -> Q3_STATES.contains(p.state))
                .name("person-filter").uid("person-filter");

        final DataStream<Auction> category10 = g(env
                .addSource(new RefAuctionSource(auctionRate, durationSec, maxEventAgeMs, querySchedule, rate))
                .name("auction-source").uid("auction-source"), "auction", "auction-source")
                .filter(a -> a.category == Q3_CATEGORY)
                .name("auction-filter").uid("auction-filter");

        final SingleOutputStreamOperator<Tuple5<String, String, String, Long, Long>> joined = sellers
                .keyBy((KeySelector<Person, Long>) p -> p.id)
                .connect(category10.keyBy((KeySelector<Auction, Long>) a -> a.seller))
                .process(new LocalItemJoin(ttlSec * 1000L))
                .returns(TypeInformation.of(
                        new TypeHint<Tuple5<String, String, String, Long, Long>>() {}));
        g(joined.setParallelism(heavyPar).name("q3-state-join").uid("q3-state-join"),
                "join", "q3-state-join");

        final DataStreamSink<Tuple5<String, String, String, Long, Long>> sink = joined
                .addSink(new LocalItemSink()).name("q3-sink").uid("q3-sink");
        if (slotSharing != GraphConfig.SlotSharingMode.SHARED) {
            sink.slotSharingGroup("snk");
        }
    }

    /**
     * Beam's Query3 JoinDoFn in Flink terms. Per seller id: the person, once seen, is kept and
     * every auction of theirs is emitted as it arrives; auctions that come first wait in a list
     * and are emitted when the person shows up. Both expire after the TTL, measured in
     * processing time — event time here IS the wall clock (NexmarkEpochs), and processing-time
     * timers spare the graph two watermark operators Q3 otherwise has no use for.
     */
    public static class LocalItemJoin extends KeyedCoProcessFunction<
            Long, Person, Auction, Tuple5<String, String, String, Long, Long>> {
        private static final long serialVersionUID = 1L;
        private final long ttlMs;
        private transient ValueState<Person> person;
        private transient ListState<Auction> pending;
        private transient ValueState<Long> expiry;

        public LocalItemJoin(long ttlMs) {
            this.ttlMs = ttlMs;
        }

        @Override
        public void open(org.apache.flink.api.common.functions.OpenContext ctx) {
            person = getRuntimeContext().getState(
                    new ValueStateDescriptor<>("person", TypeInformation.of(Person.class)));
            pending = getRuntimeContext().getListState(
                    new ListStateDescriptor<>("pending", TypeInformation.of(Auction.class)));
            expiry = getRuntimeContext().getState(
                    new ValueStateDescriptor<>("expiry", TypeInformation.of(Long.class)));
        }

        private void armExpiry(Context ctx) throws Exception {
            if (expiry.value() == null) {
                final long at = ctx.timerService().currentProcessingTime() + ttlMs;
                ctx.timerService().registerProcessingTimeTimer(at);
                expiry.update(at);
            }
        }

        @Override
        public void processElement1(Person p, Context ctx,
                                    Collector<Tuple5<String, String, String, Long, Long>> out)
                throws Exception {
            person.update(p);
            // Fifth field: when the pair could first exist (the later input), for LatencyMeter.
            for (Auction a : pending.get()) {
                out.collect(Tuple5.of(p.name, p.city, p.state, a.id,
                        Math.max(p.dateTime.getMillis(), a.dateTime.getMillis())));
            }
            pending.clear();
            armExpiry(ctx);
        }

        @Override
        public void processElement2(Auction a, Context ctx,
                                    Collector<Tuple5<String, String, String, Long, Long>> out)
                throws Exception {
            final Person p = person.value();
            if (p != null) {
                out.collect(Tuple5.of(p.name, p.city, p.state, a.id,
                        Math.max(p.dateTime.getMillis(), a.dateTime.getMillis())));
            } else {
                pending.add(a);
                armExpiry(ctx);
            }
        }

        @Override
        public void onTimer(long ts, OnTimerContext ctx,
                            Collector<Tuple5<String, String, String, Long, Long>> out) {
            person.clear();
            pending.clear();
            expiry.clear();
        }
    }

    /** Counts suggestions, so a Q3 that matches nothing is visible. */
    public static class LocalItemSink
            extends RichSinkFunction<Tuple5<String, String, String, Long, Long>> {
        private static final long serialVersionUID = 1L;
        private long received = 0;
        private long lastLog = 0;
        private transient LatencyMeter latency;

        @Override
        public void open(org.apache.flink.api.common.functions.OpenContext ctx) {
            latency = new LatencyMeter(getRuntimeContext().getMetricGroup());
        }

        @Override
        public void invoke(Tuple5<String, String, String, Long, Long> v, Context ctx) {
            received++;
            latency.record(v.f4);
            final long now = System.currentTimeMillis();
            if (now - lastLog > 5000) {
                lastLog = now;
                System.out.printf("[Q3-Sink-%d] matches=%,d last=(%s,%s,%s,auction=%d)%n",
                        getRuntimeContext().getTaskInfo().getIndexOfThisSubtask() + 1,
                        received, v.f0, v.f1, v.f2, v.f3);
            }
        }
    }

    // ================================================================
    //   Q5 — Hot Items
    //     Which auctions received the most bids in the last 10 seconds,
    //     re-evaluated every 5 seconds (Beam's NexmarkConfiguration
    //     defaults: windowSizeSec=10, windowPeriodSec=5).
    // ================================================================
    //
    // WHY Q5 (2026-10-04). It is the generalisation test for the placement agent: keyed window
    // state like Q8's join, but held by a DIFFERENT operator — a one-input sliding-window
    // aggregation instead of a two-input join. The agent never sees operator names, only
    // load/disk profiles, so a table trained on Q8 and frozen should place this operator by
    // what it does. Whether it writes enough to disk for a capped disk to matter is an
    // empirical question the pilot answers before any campaign.
    //
    // The graph has the same shape as Q8's under PER_STAGE sharing — four stages (bids,
    // count, max, sink), eight slices at parallelism 2 — so the cluster's 12 slots and the
    // agent's state encoding carry over unchanged.
    //
    // WINDOW AND SLIDE ARE ARGUMENT 3 (2026-10-09), "size" or "size:slide" in seconds. The harness
    // already passes JOB_WINDOW there (default "10"), which this job ignored. "10" — or anything
    // without a slide — keeps Beam's proportion, slide = size/2, so every earlier Q5 campaign is
    // reproduced as is. "60:1" keeps the ORIGINAL NEXMark proportion that CAPSys uses
    // (Query5.java: timeWindow(60 min, 1 min), "RANGE 60 MINUTE SLIDE 1 MINUTE") at a scale a
    // campaign can measure; "3600:60" is CAPSys exactly. size/slide is how many windows each bid
    // falls into at once: 2 with Beam's values, 60 with the original — and so how many counters
    // per auction the state holds, which is what decides whether the state reaches the disk.
    static Duration[] q5Window(String arg) {
        long size = 10, slide = 5;
        if (arg != null && !arg.isEmpty()) {
            final String[] parts = arg.split(":");
            size = Long.parseLong(parts[0].trim());
            slide = parts.length > 1 ? Long.parseLong(parts[1].trim()) : Math.max(1, size / 2);
        }
        if (slide <= 0 || slide > size) {
            throw new IllegalArgumentException("Q5 window needs 0 < slide <= size, got " + arg);
        }
        return new Duration[] {Duration.ofSeconds(size), Duration.ofSeconds(slide)};
    }

    private static void runQ5(StreamExecutionEnvironment env, int rate, int durationSec,
                              int heavyPar, long maxEventAgeMs, Duration[] window) {
        System.out.println("  q5: ventana " + window[0].getSeconds() + " s, paso "
                + window[1].getSeconds() + " s (" + window[0].getSeconds() / window[1].getSeconds()
                + " ventanas abiertas por puja)");
        // Q5 consumes only bids, so the whole rate is bids.
        final DataStream<Bid> bids = g(env
                .addSource(new RefBidSource(rate, durationSec, maxEventAgeMs, querySchedule, rate))
                .name("bid-source").uid("bid-source"), "bid", "bid-source")
                .assignTimestampsAndWatermarks(
                        WatermarkStrategy.<Bid>forBoundedOutOfOrderness(Duration.ofSeconds(2))
                                .withTimestampAssigner((b, ts) -> b.dateTime.getMillis()))
                .name("bid-watermarks").uid("bid-watermarks");

        // Incremental COUNT per auction and window — the canonical formulation: one small
        // accumulator per (auction, window) in RocksDB rather than every bid buffered.
        final SingleOutputStreamOperator<Tuple3<Long, Long, Long>> counts = bids
                .keyBy((KeySelector<Bid, Long>) b -> b.auction)
                .window(SlidingEventTimeWindows.of(window[0], window[1]))
                .aggregate(new CountBids(), new WithWindowEnd(),
                        TypeInformation.of(Long.class), TypeInformation.of(Long.class),
                        TypeInformation.of(new TypeHint<Tuple3<Long, Long, Long>>() {}));
        g(counts.setParallelism(heavyPar).name("hot-items-count").uid("hot-items-count"),
                "count", "hot-items-count");

        // The auction with the most bids per window, keyed by window end so it stays parallel.
        final SingleOutputStreamOperator<Tuple3<Long, Long, Long>> hottest = counts
                .keyBy((KeySelector<Tuple3<Long, Long, Long>, Long>) t -> t.f2)
                .process(new MaxPerWindow())
                .returns(TypeInformation.of(new TypeHint<Tuple3<Long, Long, Long>>() {}));
        g(hottest.name("hot-items-max").uid("hot-items-max"), "max", "hot-items-max");

        final DataStreamSink<Tuple3<Long, Long, Long>> sink = hottest
                .addSink(new HotItemsSink()).name("q5-sink").uid("q5-sink");
        if (slotSharing != GraphConfig.SlotSharingMode.SHARED) {
            sink.slotSharingGroup("snk");
        }
    }

    // ================================================================
    //   Q11 — User Sessions
    //     How many bids each bidder made in each of their sessions, a
    //     session closing after a gap without bids (Beam's
    //     NexmarkConfiguration default windowSizeSec = 10 s).
    // ================================================================
    //
    // WHY Q11 (2026-10-17). The next stateful query of DS2's Nexmark port, and a third kind of
    // keyed state: Q5 adds into fixed sliding windows, Q8 and Q3 buffer records for a join, and
    // a session window MERGES — every bid either opens a window or extends one, and overlapping
    // windows are merged in state, so the operator reads and rewrites its state on most records
    // instead of incrementing a counter. Keyed by bidder rather than by auction, which spreads
    // differently: Beam draws bidders from the recent persons with a hot-bidder ratio.
    //
    // Same shape as Q5 under PER_STAGE sharing without the max stage: bids (source + watermarks),
    // sessions, sink. The gap is argument 3 (JOB_WINDOW), seconds, default Beam's 10.
    static Duration q11Gap(String arg) {
        final long gap = (arg == null || arg.isEmpty()) ? 10 : Long.parseLong(arg.split(":")[0].trim());
        if (gap <= 0) {
            throw new IllegalArgumentException("Q11 session gap must be > 0 s, got " + arg);
        }
        return Duration.ofSeconds(gap);
    }

    private static void runQ11(StreamExecutionEnvironment env, int rate, int durationSec,
                               int heavyPar, long maxEventAgeMs, Duration gap) {
        System.out.println("  q11: sesiones por postor, se cierran tras " + gap.getSeconds() + " s sin pujas");
        final DataStream<Bid> bids = g(env
                .addSource(new RefBidSource(rate, durationSec, maxEventAgeMs, querySchedule, rate))
                .name("bid-source").uid("bid-source"), "bid", "bid-source")
                .assignTimestampsAndWatermarks(
                        WatermarkStrategy.<Bid>forBoundedOutOfOrderness(Duration.ofSeconds(2))
                                .withTimestampAssigner((b, ts) -> b.dateTime.getMillis()))
                .name("bid-watermarks").uid("bid-watermarks");

        // Incremental count per (bidder, session): the accumulator is merged when sessions merge.
        final SingleOutputStreamOperator<Tuple3<Long, Long, Long>> sessions = bids
                .keyBy((KeySelector<Bid, Long>) b -> b.bidder)
                .window(EventTimeSessionWindows.withGap(gap))
                .aggregate(new CountBids(), new WithWindowEnd(),
                        TypeInformation.of(Long.class), TypeInformation.of(Long.class),
                        TypeInformation.of(new TypeHint<Tuple3<Long, Long, Long>>() {}));
        // Named as run-placement-experiment.sh's query_heavy_vertex expects (q11 -> q11-sessions).
        g(sessions.setParallelism(heavyPar).name("q11-sessions").uid("q11-sessions"),
                "sessions", "q11-sessions");

        final DataStreamSink<Tuple3<Long, Long, Long>> sink = sessions
                .addSink(new UserSessionsSink()).name("q11-sink").uid("q11-sink");
        if (slotSharing != GraphConfig.SlotSharingMode.SHARED) {
            sink.slotSharingGroup("snk");
        }
    }

    // ================================================================
    //   Q6 — Average Selling Price by Seller
    //     For each seller, the average closing price of their last 10
    //     auctions. An auction closes at its expiry; its closing price is
    //     the highest bid at or above the reserve placed before it expired
    //     (Beam's WinningBids). Auctions that never reach their reserve
    //     do not count.
    // ================================================================
    //
    // WHY Q6 (2026-10-20). It completes CAPSys' Nexmark set (EuroSys'25 §6.1: their
    // "Q5-aggregate" = Nexmark Q6, "a stateful join operator and a process function operator").
    // The heavy operator is the winning-bids join: per auction it keeps the auction and its best
    // bid until expiry, then hands (seller, price) to a per-seller rolling average — a second,
    // lighter keyed operator with its own state, which none of the other four queries has.
    //
    // Rates: Beam's event sequence has 1 person, 3 auctions and 46 bids per epoch, and both
    // sources must walk the SAME epochs so a bid refers to an auction that exists — exactly the
    // Q8 constraint (see runQ8). The query uses auctions and bids only: 3 + 46 = 49 events per
    // epoch, the total rate rounded down to a multiple of 49.
    static final int Q6_LAST_N = 10;

    /**
     * How long a seller's last prices are kept after their last closed auction, seconds: 600
     * unless Q6_SELLER_TTL_SEC overrides it.
     *
     * <p>WHY A TTL (2026-10-23). Beam keeps every seller's last N prices forever, and the
     * generator brings new sellers all the time, so the state grows linearly with the job's
     * age: over the 8-h training the checkpoint went from 55 MB to ~430 MB and its duration to
     * 1-3.5 min, and the last third of the episodes collapsed to 2-20% whatever the placement
     * (Q5 and Q11 stayed flat at 2-8 MB). Same move as Q3's TTL: a seller idle for 10 min is
     * forgotten; an active one keeps its rolling average.
     */
    static long q6SellerTtlSec() {
        final String env = System.getenv("Q6_SELLER_TTL_SEC");
        if (env != null && !env.isEmpty()) {
            return Long.parseLong(env);
        }
        return 600L;
    }

    private static void runQ6(StreamExecutionEnvironment env, int rate, int durationSec,
                              int heavyPar, long maxEventAgeMs) {
        final int epochs = Math.max(1, rate / 49);
        final int auctionRate = 3 * epochs;
        final int bidRate = 46 * epochs;
        System.out.println("  q6: " + auctionRate + " subastas/s + " + bidRate
                + " pujas/s; promedio de las últimas " + Q6_LAST_N + " por vendedor");

        final DataStream<Auction> auctions = g(env
                .addSource(new RefAuctionSource(auctionRate, durationSec, maxEventAgeMs, querySchedule, rate))
                .name("auction-source").uid("auction-source"), "auction", "auction-source")
                .assignTimestampsAndWatermarks(
                        WatermarkStrategy.<Auction>forBoundedOutOfOrderness(Duration.ofSeconds(2))
                                .withTimestampAssigner((a, ts) -> a.dateTime.getMillis()))
                .name("auction-watermarks").uid("auction-watermarks");

        final DataStream<Bid> bids = g(env
                .addSource(new RefBidSource(bidRate, durationSec, maxEventAgeMs, querySchedule, rate))
                .name("bid-source").uid("bid-source"), "bid", "bid-source")
                .assignTimestampsAndWatermarks(
                        WatermarkStrategy.<Bid>forBoundedOutOfOrderness(Duration.ofSeconds(2))
                                .withTimestampAssigner((b, ts) -> b.dateTime.getMillis()))
                .name("bid-watermarks").uid("bid-watermarks");

        // (seller, closing price, closing time, input time) per auction that met its reserve.
        final SingleOutputStreamOperator<Tuple4<Long, Long, Long, Long>> winning = auctions
                .keyBy((KeySelector<Auction, Long>) a -> a.id)
                .connect(bids.keyBy((KeySelector<Bid, Long>) b -> b.auction))
                .process(new WinningBids())
                .returns(TypeInformation.of(new TypeHint<Tuple4<Long, Long, Long, Long>>() {}));
        g(winning.setParallelism(heavyPar).name("q6-winning-bids").uid("q6-winning-bids"),
                "winning", "q6-winning-bids");

        // (seller, average of the last N closing prices, input time).
        final SingleOutputStreamOperator<Tuple3<Long, Long, Long>> averages = winning
                .keyBy((KeySelector<Tuple4<Long, Long, Long, Long>, Long>) t -> t.f0)
                .process(new SellerAverage(Q6_LAST_N, q6SellerTtlSec()))
                .returns(TypeInformation.of(new TypeHint<Tuple3<Long, Long, Long>>() {}));
        g(averages.name("q6-seller-avg").uid("q6-seller-avg"), "avg", "q6-seller-avg");

        final DataStreamSink<Tuple3<Long, Long, Long>> sink = averages
                .addSink(new SellerAverageSink()).name("q6-sink").uid("q6-sink");
        if (slotSharing != GraphConfig.SlotSharingMode.SHARED) {
            sink.slotSharingGroup("snk");
        }
    }

    /**
     * Beam's WinningBids in Flink terms, per auction id: the auction and the best valid bid so
     * far; at the auction's expiry (an event-time timer) the winner, if any, is emitted and the
     * state cleared. A bid that arrives before its auction — the two sources run in step but on
     * different subtasks — waits in a short list until the auction shows up, and is dropped if it
     * does not within EARLY_BID_MS of its own time.
     */
    public static class WinningBids extends KeyedCoProcessFunction<
            Long, Auction, Bid, Tuple4<Long, Long, Long, Long>> {
        private static final long serialVersionUID = 1L;
        private static final long EARLY_BID_MS = 30_000L;
        private transient ValueState<Auction> auction;
        private transient ValueState<Long> bestPrice;
        private transient ValueState<Long> bestInput;
        private transient ListState<Bid> early;

        @Override
        public void open(org.apache.flink.api.common.functions.OpenContext ctx) {
            auction = getRuntimeContext().getState(
                    new ValueStateDescriptor<>("auction", TypeInformation.of(Auction.class)));
            bestPrice = getRuntimeContext().getState(
                    new ValueStateDescriptor<>("best-price", TypeInformation.of(Long.class)));
            bestInput = getRuntimeContext().getState(
                    new ValueStateDescriptor<>("best-input", TypeInformation.of(Long.class)));
            early = getRuntimeContext().getListState(
                    new ListStateDescriptor<>("early-bids", TypeInformation.of(Bid.class)));
        }

        private void offer(Auction a, Bid b) throws Exception {
            final long t = b.dateTime.getMillis();
            if (b.price < a.reserve || t < a.dateTime.getMillis() || t >= a.expires.getMillis()) {
                return;
            }
            final Long best = bestPrice.value();
            if (best == null || b.price > best) {
                bestPrice.update(b.price);
                bestInput.update(Math.max(t, a.dateTime.getMillis()));
            }
        }

        @Override
        public void processElement1(Auction a, Context ctx,
                                    Collector<Tuple4<Long, Long, Long, Long>> out) throws Exception {
            auction.update(a);
            for (Bid b : early.get()) {
                offer(a, b);
            }
            early.clear();
            ctx.timerService().registerEventTimeTimer(a.expires.getMillis());
        }

        @Override
        public void processElement2(Bid b, Context ctx,
                                    Collector<Tuple4<Long, Long, Long, Long>> out) throws Exception {
            final Auction a = auction.value();
            if (a != null) {
                offer(a, b);
            } else {
                early.add(b);
                ctx.timerService().registerEventTimeTimer(b.dateTime.getMillis() + EARLY_BID_MS);
            }
        }

        @Override
        public void onTimer(long ts, OnTimerContext ctx,
                            Collector<Tuple4<Long, Long, Long, Long>> out) throws Exception {
            final Auction a = auction.value();
            if (a == null) {
                early.clear();                       // bids whose auction never came
                return;
            }
            if (ts < a.expires.getMillis()) {
                return;                              // an early-bid timer, the auction is still open
            }
            final Long best = bestPrice.value();
            if (best != null) {
                // Fourth field: when the result could first exist — the auction's close.
                out.collect(Tuple4.of(a.seller, best, a.expires.getMillis(), a.expires.getMillis()));
            }
            auction.clear();
            bestPrice.clear();
            bestInput.clear();
            early.clear();
        }
    }

    /** Per seller: the average of the last N closing prices, emitted on every new one. */
    public static class SellerAverage extends KeyedProcessFunction<
            Long, Tuple4<Long, Long, Long, Long>, Tuple3<Long, Long, Long>> {
        private static final long serialVersionUID = 1L;
        private final int lastN;
        private final long ttlSec;
        private transient ListState<Long> prices;

        public SellerAverage(int lastN, long ttlSec) {
            this.lastN = lastN;
            this.ttlSec = ttlSec;
        }

        @Override
        public void open(org.apache.flink.api.common.functions.OpenContext ctx) {
            final ListStateDescriptor<Long> desc =
                    new ListStateDescriptor<>("last-prices", TypeInformation.of(Long.class));
            desc.enableTimeToLive(StateTtlConfig.newBuilder(java.time.Duration.ofSeconds(ttlSec))
                    .setUpdateType(StateTtlConfig.UpdateType.OnCreateAndWrite)
                    .setStateVisibility(StateTtlConfig.StateVisibility.NeverReturnExpired)
                    .cleanupInRocksdbCompactFilter(1000)
                    .build());
            prices = getRuntimeContext().getListState(desc);
        }

        @Override
        public void processElement(Tuple4<Long, Long, Long, Long> w, Context ctx,
                                   Collector<Tuple3<Long, Long, Long>> out) throws Exception {
            final java.util.ArrayList<Long> kept = new java.util.ArrayList<>();
            for (Long p : prices.get()) {
                kept.add(p);
            }
            kept.add(w.f1);
            while (kept.size() > lastN) {
                kept.remove(0);
            }
            prices.update(kept);
            long sum = 0;
            for (long p : kept) {
                sum += p;
            }
            out.collect(Tuple3.of(w.f0, sum / kept.size(), w.f3));
        }
    }

    /** Counts averages, so a Q6 that emits nothing is visible. */
    public static class SellerAverageSink extends RichSinkFunction<Tuple3<Long, Long, Long>> {
        private static final long serialVersionUID = 1L;
        private long received = 0;
        private long lastLog = 0;
        private transient LatencyMeter latency;

        @Override
        public void open(org.apache.flink.api.common.functions.OpenContext ctx) {
            latency = new LatencyMeter(getRuntimeContext().getMetricGroup());
        }

        @Override
        public void invoke(Tuple3<Long, Long, Long> v, Context ctx) {
            received++;
            latency.record(v.f2);   // the auction's close: when its price could first be known
            final long now = System.currentTimeMillis();
            if (now - lastLog > 5000) {
                lastLog = now;
                System.out.printf("[Q6-Sink-%d] averages=%,d last=(seller=%d,avg=%d)%n",
                        getRuntimeContext().getTaskInfo().getIndexOfThisSubtask() + 1,
                        received, v.f0, v.f1);
            }
        }
    }

    /** Counts sessions, so a Q11 that emits nothing is visible. */
    public static class UserSessionsSink extends RichSinkFunction<Tuple3<Long, Long, Long>> {
        private static final long serialVersionUID = 1L;
        private long received = 0;
        private long lastLog = 0;
        private transient LatencyMeter latency;

        @Override
        public void open(org.apache.flink.api.common.functions.OpenContext ctx) {
            latency = new LatencyMeter(getRuntimeContext().getMetricGroup());
        }

        @Override
        public void invoke(Tuple3<Long, Long, Long> v, Context ctx) {
            received++;
            latency.record(v.f2);   // the session's end: last bid + gap, when its count is final
            final long now = System.currentTimeMillis();
            if (now - lastLog > 5000) {
                lastLog = now;
                System.out.printf("[Q11-Sink-%d] sessions=%,d last=(bidder=%d,bids=%d,end=%d)%n",
                        getRuntimeContext().getTaskInfo().getIndexOfThisSubtask() + 1,
                        received, v.f0, v.f1, v.f2);
            }
        }
    }

    /** Bids per (auction, window), one long per key: Q5's incremental aggregate. */
    public static class CountBids implements AggregateFunction<Bid, Long, Long> {
        private static final long serialVersionUID = 1L;
        @Override public Long createAccumulator() { return 0L; }
        @Override public Long add(Bid b, Long acc) { return acc + 1; }
        @Override public Long getResult(Long acc) { return acc; }
        @Override public Long merge(Long a, Long b) { return a + b; }
    }

    /** Attaches the window end, the key of the next stage: (auction, count, windowEnd). */
    public static class WithWindowEnd
            extends ProcessWindowFunction<Long, Tuple3<Long, Long, Long>, Long, TimeWindow> {
        private static final long serialVersionUID = 1L;
        @Override
        public void process(Long auction, Context ctx, Iterable<Long> counts,
                            Collector<Tuple3<Long, Long, Long>> out) {
            out.collect(Tuple3.of(auction, counts.iterator().next(), ctx.window().getEnd()));
        }
    }

    /**
     * Keeps the highest count seen for one window end and emits it when the watermark passes
     * that end — by then every count for the window has arrived, since they are all emitted
     * when the same window fires upstream.
     */
    public static class MaxPerWindow extends KeyedProcessFunction<
            Long, Tuple3<Long, Long, Long>, Tuple3<Long, Long, Long>> {
        private static final long serialVersionUID = 1L;
        private transient ValueState<Tuple3<Long, Long, Long>> best;

        @Override
        public void open(org.apache.flink.api.common.functions.OpenContext ctx) {
            best = getRuntimeContext().getState(new ValueStateDescriptor<>(
                    "best", TypeInformation.of(new TypeHint<Tuple3<Long, Long, Long>>() {})));
        }

        @Override
        public void processElement(Tuple3<Long, Long, Long> v, Context ctx,
                                   Collector<Tuple3<Long, Long, Long>> out) throws Exception {
            final Tuple3<Long, Long, Long> current = best.value();
            if (current == null) {
                ctx.timerService().registerEventTimeTimer(v.f2);
            }
            if (current == null || v.f1 > current.f1) {
                best.update(v);
            }
        }

        @Override
        public void onTimer(long ts, OnTimerContext ctx,
                            Collector<Tuple3<Long, Long, Long>> out) throws Exception {
            final Tuple3<Long, Long, Long> winner = best.value();
            if (winner != null) {
                out.collect(winner);
            }
            best.clear();
        }
    }

    /** Reports the hottest auction per window, so a Q5 that emits nothing is visible. */
    public static class HotItemsSink extends RichSinkFunction<Tuple3<Long, Long, Long>> {
        private static final long serialVersionUID = 1L;
        private long received = 0;
        private long lastLog = 0;
        private transient LatencyMeter latency;

        @Override
        public void open(org.apache.flink.api.common.functions.OpenContext ctx) {
            latency = new LatencyMeter(getRuntimeContext().getMetricGroup());
        }

        @Override
        public void invoke(Tuple3<Long, Long, Long> v, Context ctx) {
            received++;
            latency.record(v.f2);   // the window's end: when its count could first be final
            final long now = System.currentTimeMillis();
            if (now - lastLog > 5000) {
                lastLog = now;
                System.out.printf("[Q5-Sink-%d] windows=%,d last=(auction=%d,bids=%d,end=%d)%n",
                        getRuntimeContext().getTaskInfo().getIndexOfThisSubtask() + 1,
                        received, v.f0, v.f1, v.f2);
            }
        }
    }

    /**
     * Counts matches and reports them, because a Q8 that emits nothing looks exactly
     * like a Q8 that works. The project's own generator drew person ids and auction
     * sellers independently at random, so the join produced zero rows in every
     * campaign; this sink is the check that the reference sources fixed it.
     */
    public static class NewUsersSink extends RichSinkFunction<Tuple4<Long, String, Long, Long>> {
        private static final long serialVersionUID = 1L;
        private long received = 0;
        private long lastLog = 0;
        private transient LatencyMeter latency;

        @Override
        public void open(org.apache.flink.api.common.functions.OpenContext ctx) {
            latency = new LatencyMeter(getRuntimeContext().getMetricGroup());
        }

        @Override
        public void invoke(Tuple4<Long, String, Long, Long> v, Context ctx) {
            received++;
            latency.record(v.f3);
            final long now = System.currentTimeMillis();
            if (now - lastLog > 5000) {
                lastLog = now;
                System.out.printf("[Q8-Sink-%d] matches=%,d last=(person=%d,name=%s,reserve=%d)%n",
                        getRuntimeContext().getTaskInfo().getIndexOfThisSubtask() + 1,
                        received, v.f0, v.f1, v.f2);
            }
        }
    }
}
