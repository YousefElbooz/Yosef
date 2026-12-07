# Technical Reading - Daily Questions

Read the portion first, then answer the 5 questions **in your own words, by hand or typed, without AI**. If you can't answer one, re-read that part. Page numbers are for the edition named; other editions differ, so go by chapter and section.

## Books

- **APOSD** = A Philosophy of Software Design, 2nd ed. (John Ousterhout, 2021)
- **SDI** = System Design Interview Vol. 1 (Alex Xu, 2020)
- **DDIA** = Designing Data-Intensive Applications, 1st ed. (Martin Kleppmann, O'Reilly 2017)
- **PGI** = PostgreSQL 14 Internals (Egor Rogov, Postgres Professional, free PDF)


## A Philosophy of Software Design, 2nd ed. (John Ousterhout, 2021)

### T01 - Sat 05 Dec 2026 - Ch 1-2: Introduction; The Nature of Complexity (~12 pp)
1. How does Ousterhout define complexity? Why does he define it from the reader's point of view, not the writer's?
2. Name the three symptoms of complexity and give one example of each from code you have written.
3. What are the two root causes of complexity (dependencies and obscurity)? Explain each in your own words.
4. Why does he say complexity is incremental? What does that mean for 'just this one quick hack'?
5. Pick one Dentafolio module. Which of the three symptoms shows up most there, and why?

### T02 - Sun 06 Dec 2026 - Ch 3: Working Code Isn't Enough (strategic vs. tactical programming) (~8 pp)
1. Define tactical programming and strategic programming.
2. What is a 'tactical tornado' and why do managers often reward one?
3. Roughly what share of development time does he suggest investing in design, and what is the payoff?
4. What does he argue about startups and investment (Facebook vs. Google/VMware)?
5. Describe one tactical decision you made at PentaValue or Dentafolio. What did it cost later?

### T03 - Mon 07 Dec 2026 - Ch 4: Modules Should Be Deep (~10 pp)
1. What is the difference between a module's interface and its implementation? Formal vs. informal interface?
2. What makes a module deep versus shallow? Give his examples of deep modules (Unix file I/O, garbage collector).
3. What is 'classitis' and why is it harmful?
4. What is his criticism of the Java I/O classes (FileInputStream / BufferedInputStream)?
5. Find one shallow class or service in your code. How would you make it deeper?

### T04 - Tue 08 Dec 2026 - Ch 5: Information Hiding (and Leakage) (~12 pp)
1. What is information hiding and what are its two main benefits?
2. What is information leakage? What is 'back-door' leakage?
3. Why is temporal decomposition a red flag? Give an example.
4. What lessons does the HTTP server example teach (reading vs. parsing, default values)?
5. How do good defaults reduce what callers need to know? Name one default you should add in Dentafolio.

### T05 - Wed 09 Dec 2026 - Ch 6: General-Purpose Modules Are Deeper (~9 pp)
1. What does 'somewhat general-purpose' mean?
2. In the text editor example, why are general insert/delete methods better than specialized ones like backspace()?
3. List the questions he gives to find the right balance between general and special-purpose.
4. Explain 'push specialization upwards (and downwards)'.
5. Take one Dentafolio API endpoint. Is it too specialized or too general? How would you redesign it?

### T06 - Thu 10 Dec 2026 - Ch 7: Different Layer, Different Abstraction (~9 pp)
1. Why are pass-through methods a red flag?
2. When is interface duplication acceptable (e.g., dispatchers)?
3. What is the hidden cost of decorators? What alternatives does he suggest?
4. What are pass-through variables, and how does a context object help?
5. In a NestJS controller -> service -> repository stack, where is an abstraction duplicated without adding value?

### T07 - Sat 12 Dec 2026 - Ch 8: Pull Complexity Downwards (~6 pp)
1. State the principle in one sentence.
2. Why are configuration parameters often a way of pushing complexity upward?
3. What does the text-editor selection/line example show?
4. When does pulling complexity down go too far?
5. Give one example where your module forced callers to do work the module should have done.

### T08 - Sun 13 Dec 2026 - Ch 9: Better Together or Better Apart? (~12 pp)
1. What are the reasons to combine two pieces of code (shared information, simpler interface, less duplication)?
2. Why should general-purpose and special-purpose code be separated?
3. Is method length a good reason to split a method? What is the real criterion?
4. What is the 'conjoined methods' red flag?
5. When should a long method stay long? Give an example from your own code.

### T09 - Mon 14 Dec 2026 - Ch 10: Define Errors Out of Existence (~14 pp)
1. Why do exceptions add so much complexity?
2. Explain the Tcl unset, Windows file-deletion, and Java substring examples.
3. What is exception masking? Use TCP as the example.
4. What is exception aggregation? Use the web server example.
5. When is 'just crash' the right answer? Apply this to one error path in Dentafolio.

### T10 - Tue 15 Dec 2026 - Ch 11: Design It Twice (~4 pp)
1. State the principle.
2. What alternatives does he compare for the text editor's text class?
3. Why do very smart people often skip this practice?
4. How should you compare two designs (criteria)?
5. Design Dentafolio appointment booking twice (two different approaches) and compare them in 5 lines.

### T11 - Wed 16 Dec 2026 - Ch 12: Why Write Comments? The Four Excuses (~6 pp)
1. List the four excuses for not writing comments.
2. What is his rebuttal to 'good code is self-documenting'?
3. What kind of information do comments capture that code can't?
4. How does he respond to 'comments get out of date'?
5. Honestly assess your own commenting habits. Which excuse do you use most?

### T12 - Thu 17 Dec 2026 - Ch 13: Comments Should Describe Things That Aren't Obvious from the Code (~16 pp)
1. Why pick conventions for comments, and what are the main categories of comments?
2. Why shouldn't comments repeat the code? Give a bad example.
3. How do lower-level comments add precision (units, boundaries, null)?
4. How do higher-level comments enhance intuition?
5. Difference between interface comments and implementation comments? Where do cross-module decisions go?

### T13 - Sat 19 Dec 2026 - Ch 14: Choosing Names (~8 pp)
1. Describe the bug caused by a bad name (the 'block' example).
2. What does 'create an image' mean for naming?
3. What makes a name precise? Give a vague name and a precise replacement.
4. Why must names be used consistently? Why avoid extra words?
5. Find 3 poorly named identifiers in Dentafolio and rename them (write old -> new).

### T14 - Sun 20 Dec 2026 - Ch 15: Write the Comments First (~5 pp)
1. Why do comments written at the end tend to be bad?
2. How are comments a design tool?
3. Why does he say early comments are fun comments?
4. What is the real cost of writing comments early?
5. Write the interface comments for the next feature you'll build before writing the code.

### T15 - Mon 21 Dec 2026 - Ch 16: Modifying Existing Code (~6 pp)
1. How do you stay strategic while modifying existing code?
2. Why should comments be kept close to the code they describe?
3. Why do comments belong in the code, not in the commit log?
4. How do you avoid duplicating documentation?
5. Why are higher-level comments easier to maintain? Why check the diffs?

### T16 - Tue 22 Dec 2026 - Ch 17: Consistency (~5 pp)
1. Give examples of consistency in a codebase.
2. How do you ensure consistency (document, enforce, 'when in Rome')?
3. How can consistency be taken too far?
4. What does inconsistent naming cost a new team member?
5. Write down 5 conventions Dentafolio should follow.

### T17 - Wed 23 Dec 2026 - Ch 18: Code Should Be Obvious (~7 pp)
1. What things make code more obvious?
2. What makes code less obvious (event-driven code, generic containers, mismatched types)?
3. What is his critique of Pair-style generic containers?
4. What is code that 'violates reader expectations'? Example?
5. What is the code-reviewer test for obviousness?

### T18 - Thu 24 Dec 2026 - Ch 19: Software Trends (~7 pp)
1. Interface inheritance vs. implementation inheritance: which does he prefer and why?
2. What risk does agile development carry, according to him?
3. What does he think about unit tests?
4. What is his criticism of test-driven development?
5. What does he say about design patterns and getters/setters?

### T19 - Sat 26 Dec 2026 - Ch 20: Designing for Performance (~10 pp)
1. How should you think about performance during design?
2. What operations are relatively expensive (network, I/O, allocation, cache misses)?
3. Why measure before modifying? What does he warn about intuition?
4. Explain 'design around the critical path'.
5. Apply to Dentafolio: which query or endpoint would you measure first, and how?

### T20 - Sun 27 Dec 2026 - Ch 21-22: Decide What Matters; Conclusion (~8 pp)
1. How do you decide what matters in a design?
2. Why minimize what matters?
3. How do you emphasize the things that matter?
4. What mistakes do people make (treating too much as important, or missing what matters)?
5. Write your personal top-3 design principles from this book.


## System Design Interview Vol. 1 (Alex Xu, 2020)

### T21 - Sun 24 Jan 2027 - Ch 1 (part 1): Scale from zero to millions - single server, database, scaling, load balancer, DB replication (~10 pp)
1. Vertical vs. horizontal scaling: pros and cons of each.
2. What does the load balancer do, and why do the web servers use private IPs?
3. In master/slave replication, where do reads and writes go? What are the benefits?
4. What happens when the master database goes offline?
5. Draw Dentafolio's current architecture. What is the single point of failure?

### T22 - Mon 25 Jan 2027 - Ch 1 (part 2): cache, CDN, stateless web tier, data centers, message queue, logging/metrics, sharding (~14 pp)
1. Cache considerations: when to use, expiration, consistency, eviction, single point of failure.
2. CDN considerations: cost, TTL, fallback, invalidation.
3. Why move session state out of the web tier?
4. Sharding challenges: resharding, the celebrity (hotspot) problem, joins.
5. Write the book's 'millions of users' checklist from memory.

### T23 - Tue 26 Jan 2027 - Ch 2: Back-of-the-envelope Estimation (~8 pp)
1. Write the powers-of-two table (KB to PB).
2. Order these by latency: L1 cache, main memory, SSD read, disk seek, round trip within a data center, round trip CA->Netherlands.
3. How much downtime per year does 99.9% vs. 99.99% allow?
4. Redo the Twitter QPS and storage estimate without looking.
5. Estimate Dentafolio storage for 500 clinics over 5 years (patients, appointments, X-ray images).

### T24 - Wed 27 Jan 2027 - Ch 3: A Framework for System Design Interviews (~10 pp)
1. What are the 4 steps of the framework?
2. What questions should you ask in step 1 (requirements)?
3. Why must you get buy-in on the high-level design before the deep dive?
4. List the dos and don'ts.
5. How would you split 45 minutes across the 4 steps?

### T25 - Thu 28 Jan 2027 - Ch 4 (part 1): Rate Limiter - requirements, placement, algorithms (~10 pp)
1. Client-side vs. server-side vs. middleware/API gateway rate limiting: tradeoffs.
2. Explain the token bucket algorithm and its two parameters.
3. What is the edge problem of the fixed window counter?
4. Sliding window log vs. sliding window counter: memory vs. accuracy.
5. Which algorithm would you use for Dentafolio's login endpoint, and with what limits?

### T26 - Sun 31 Jan 2027 - Ch 4 (part 2): Rate Limiter - architecture, rules, headers, distributed issues (~8 pp)
1. How do Redis INCR and EXPIRE implement a counter?
2. What HTTP status and headers does a rate limiter return?
3. How do you solve the race condition (Lua script, sorted sets)?
4. How do multiple rate limiter servers stay in sync?
5. Hard vs. soft rate limiting; rate limiting at layer 3 vs. layer 7.

### T27 - Mon 01 Feb 2027 - Ch 5: Design Consistent Hashing (~10 pp)
1. What is the rehashing problem with hash(key) % N?
2. How do the hash ring and server lookup work?
3. What are the two problems with the basic approach?
4. How do virtual nodes fix them? What is the tradeoff?
5. Which keys move when a server is added or removed? Name 2 real systems that use consistent hashing.

### T28 - Tue 02 Feb 2027 - Ch 6 (part 1): Key-Value Store - single server, CAP, partition, replication, quorum (~10 pp)
1. Explain CAP. Give an example of a CP system and an AP system.
2. How is data partitioned in this design?
3. How are replicas chosen on the ring?
4. Explain N, W, R. What configuration gives fast reads? Strong consistency?
5. Strong vs. weak vs. eventual consistency.

### T29 - Wed 03 Feb 2027 - Ch 6 (part 2): Key-Value Store - vector clocks, failure handling, write/read path (~12 pp)
1. How do vector clocks detect conflicts? What are their downsides?
2. How does the gossip protocol detect failures?
3. Explain sloppy quorum and hinted handoff.
4. How do Merkle trees speed up anti-entropy?
5. Describe the write path (commit log, memtable, SSTable) and the read path with a Bloom filter.

### T30 - Thu 04 Feb 2027 - Ch 7: Design a Unique ID Generator in Distributed Systems (~8 pp)
1. What are the requirements?
2. What are the problems with multi-master auto-increment?
3. Pros and cons of UUIDs.
4. What is a ticket server and what's its weakness?
5. Draw the Twitter Snowflake bit layout. What happens if clocks are not synced?

### T31 - Sun 07 Feb 2027 - Ch 8: Design a URL Shortener (~10 pp)
1. What are the API endpoints? 301 vs. 302 redirect: which and why?
2. Hash + collision resolution vs. base-62 conversion: compare.
3. How long must the short URL be? Show the calculation.
4. Walk through the redirect flow with a cache.
5. How would you add click analytics?

### T32 - Mon 08 Feb 2027 - Ch 9: Design a Web Crawler (~14 pp)
1. List the main components.
2. BFS vs. DFS for crawling: why BFS?
3. How does the URL frontier handle politeness and priority?
4. How do you handle robots.txt and duplicate content?
5. What are spider traps and how do you avoid them?

### T33 - Tue 09 Feb 2027 - Ch 10: Design a Notification System (~10 pp)
1. Notification types and their providers (APNs, FCM, SMS, email).
2. How is contact info gathered and stored?
3. Draw the improved high-level design with queues.
4. How do you prevent data loss and duplicate notifications?
5. Apply it: design Dentafolio appointment reminders (settings, retries, templates, rate limiting).

### T34 - Wed 10 Feb 2027 - Ch 11: Design a News Feed System (~8 pp)
1. Feed publishing vs. news feed building flows.
2. Fanout on write vs. fanout on read: pros, cons, and the hybrid.
3. How is the celebrity problem handled?
4. Describe the feed retrieval deep dive.
5. What are the cache tiers and what does each store?

### T35 - Thu 11 Feb 2027 - Ch 12 (part 1): Design a Chat System - protocols and high-level design (~10 pp)
1. Polling vs. long polling vs. WebSocket.
2. What are the stateless, stateful and third-party services in this design?
3. Why a key-value store for chat history?
4. How are message IDs generated and ordered?
5. How does Socket.io in your Dentafolio admin panel relate to this design?

### T36 - Sun 14 Feb 2027 - Ch 12 (part 2): Chat System - message flows, multi-device sync, group chat, presence (~8 pp)
1. Walk through the 1-on-1 message flow.
2. How does cur_max_message_id enable multi-device sync?
3. How does group chat work, and why does it limit group size?
4. How does presence work with heartbeats?
5. How are online status changes fanned out?

### T37 - Mon 15 Feb 2027 - Ch 13: Design a Search Autocomplete System (~14 pp)
1. How does a trie with cached top-k work?
2. What does the data gathering service do?
3. What does the query service do and how is it optimized?
4. How is the trie stored?
5. How do you scale storage (sharding) and filter bad suggestions?

### T38 - Tue 16 Feb 2027 - Ch 14: Design YouTube (~16 pp)
1. Describe the video upload flow.
2. What is the transcoding DAG?
3. What are the common streaming protocols?
4. How do you reduce CDN cost?
5. How are errors handled (recoverable vs. non-recoverable)?

### T39 - Wed 17 Feb 2027 - Ch 15-16: Design Google Drive; The Learning Continues (~16 pp)
1. Block servers, delta sync and compression: how do they work?
2. How are sync conflicts resolved?
3. Why does the metadata DB need strong consistency?
4. Why long polling for the notification service?
5. Apply it: how would you store and serve X-ray images in Dentafolio?


## Designing Data-Intensive Applications, 1st ed. (Martin Kleppmann, O'Reilly 2017)

### T40 - Thu 18 Feb 2027 - Ch 1 (p3-10): Thinking about data systems; Reliability (~8 pp)
1. Why are the boundaries between databases, queues and caches becoming blurry?
2. What is the difference between a fault and a failure?
3. Hardware faults vs. software errors: which are more correlated, and why does that matter?
4. List the ways to reduce human error.
5. List 3 reliability risks in Dentafolio today.

### T41 - Sun 21 Feb 2027 - Ch 1 (p10-17): Scalability - describing load and performance (~8 pp)
1. What are load parameters? Give 3 for Dentafolio.
2. Explain Twitter's two approaches to home timelines and why they moved to a hybrid.
3. Why are percentiles better than the mean?
4. What is tail latency amplification?
5. How would you measure p50/p95/p99 for one Dentafolio endpoint?

### T42 - Mon 22 Feb 2027 - Ch 1 (p17-24): Approaches for coping with load; Maintainability (~8 pp)
1. Scaling up vs. scaling out vs. elastic systems.
2. Why is there no one-size-fits-all scalable architecture?
3. What does good operability require?
4. Accidental vs. essential complexity: how do abstractions help?
5. What is evolvability?

### T43 - Tue 23 Feb 2027 - Ch 2 (p27-36): Relational vs. document model; object-relational mismatch; many-to-one (~9 pp)
1. What forces drove the adoption of NoSQL?
2. What is the object-relational impedance mismatch?
3. In the LinkedIn resume example, why does the JSON document have better locality?
4. Why do we normalize and use IDs instead of storing text like 'Greater Seattle Area'?
5. Why do many-to-one relationships fit the document model poorly?

### T44 - Wed 24 Feb 2027 - Ch 2 (p36-42): Are document DBs repeating history? Relational vs. document today (~7 pp)
1. How did the network (CODASYL) model use access paths?
2. What did the relational model's query optimizer change?
3. Schema-on-read vs. schema-on-write.
4. What are the locality tradeoffs?
5. When would you use JSONB in Dentafolio's Postgres, and when not?

### T45 - Thu 25 Feb 2027 - Ch 2 (p42-49): Query languages - declarative, MapReduce querying (~8 pp)
1. Why are declarative languages easier to optimize and parallelize?
2. What does the CSS vs. JavaScript DOM example show?
3. What constraints do map and reduce functions have?
4. How is MongoDB's aggregation pipeline related to SQL?
5. Write one Dentafolio report query in SQL by hand (no AI).

### T46 - Sun 28 Feb 2027 - Ch 2 (p49-63): Graph-like data models (~14 pp)
1. Describe the property graph model (vertices, edges, properties).
2. Read the Cypher example: what does it query?
3. How does the same query look in SQL with WITH RECURSIVE?
4. What is a triple-store?
5. Why do AML/fraud systems often use graph models? Connect to your FinTech work.

### T47 - Mon 01 Mar 2027 - Ch 3 (p69-76): Simplest DB; hash indexes; compaction (~7 pp)
1. Why is an append-only log fast for writes?
2. How does a Bitcask-style in-memory hash index work?
3. Explain compaction and segment merging.
4. How are deletions (tombstones) and crash recovery handled?
5. What are the limits of hash indexes?

### T48 - Tue 02 Mar 2027 - Ch 3 (p76-79): SSTables and LSM-trees (~6 pp)
1. What advantages do SSTables have over hash-indexed log segments?
2. What is a memtable and how is it made durable?
3. Which databases use LSM-trees?
4. How do Bloom filters help reads?
5. Size-tiered vs. leveled compaction.

### T49 - Wed 03 Mar 2027 - Ch 3 (p79-85): B-trees; comparing B-trees and LSM-trees (~7 pp)
1. Describe B-tree pages and the branching factor.
2. How are B-trees made reliable (WAL, latches)?
3. List some B-tree optimizations.
4. Compare write amplification and throughput of LSM vs. B-tree.
5. Which does Postgres use, and what does that mean for write-heavy tables?

### T50 - Thu 04 Mar 2027 - Ch 3 (p85-93): Other indexing structures; OLTP vs. OLAP (~8 pp)
1. Heap file vs. clustered index.
2. What is a covering index?
3. Why does the column order of a multi-column index matter?
4. Why are in-memory databases fast (it's not just avoiding disk reads)?
5. List the differences between OLTP and OLAP.

### T51 - Sun 07 Mar 2027 - Ch 3 (p93-104): Data warehousing; column storage (~11 pp)
1. What is ETL?
2. Star schema vs. snowflake schema.
3. Why does column-oriented storage help analytics?
4. How does bitmap encoding compress columns?
5. Materialized views and data cubes: would Dentafolio's analytics dashboard benefit?

### T52 - Mon 08 Mar 2027 - Ch 4 (p111-122): Formats for encoding data; Thrift and Protocol Buffers (~11 pp)
1. What are the problems with language-specific serialization (e.g., Java serialization)?
2. What are JSON's problems with numbers and binary data?
3. How do field tags work in Protocol Buffers?
4. Define forward and backward compatibility.
5. Why can't you add a 'required' field later?

### T53 - Tue 09 Mar 2027 - Ch 4 (p122-131): Avro; the merits of schemas (~9 pp)
1. Writer's schema vs. reader's schema.
2. What are Avro's schema evolution rules?
3. How does the reader know the writer's schema?
4. Why do Avro schemas suit dynamically generated schemas?
5. List the merits of schemas.

### T54 - Wed 10 Mar 2027 - Ch 4 (p131-139): Modes of dataflow (~8 pp)
1. Why does 'data outlive code' in databases?
2. REST vs. SOAP.
3. What are the problems with RPC?
4. How should APIs be versioned?
5. Message brokers and actor frameworks: what do they give you?

### T55 - Thu 11 Mar 2027 - Ch 5 (p151-158): Leaders and followers; sync vs. async; outages (~8 pp)
1. How does leader-based replication work?
2. What is semi-synchronous replication?
3. How do you set up a new follower without downtime?
4. What can go wrong in failover (split brain, lost writes, the GitHub incident)?
5. If Dentafolio's DB server died now, what would happen? What would you change?

### T56 - Sun 14 Mar 2027 - Ch 5 (p158-161): Implementation of replication logs (~4 pp)
1. What are the problems with statement-based replication?
2. Why does WAL shipping couple replication to the storage engine?
3. What is logical (row-based) log replication?
4. When is trigger-based replication used?
5. Postgres streaming replication vs. logical replication: which is which?

### T57 - Mon 15 Mar 2027 - Ch 5 (p161-167): Problems with replication lag (~6 pp)
1. What does 'eventual consistency' really promise?
2. List the techniques for read-after-write consistency.
3. What are monotonic reads?
4. What are consistent prefix reads?
5. A receptionist books an appointment and doesn't see it on refresh. Diagnose and fix.

### T58 - Tue 16 Mar 2027 - Ch 5 (p168-176): Multi-leader replication (~9 pp)
1. What are the use cases (multi-datacenter, offline clients, collaborative editing)?
2. How does conflict avoidance work?
3. What ways exist to converge to a consistent state?
4. What is custom conflict resolution (on write / on read)?
5. Compare circular, star and all-to-all topologies.

### T59 - Wed 17 Mar 2027 - Ch 5 (p177-184): Leaderless replication; quorums (~8 pp)
1. What are read repair and anti-entropy?
2. Why does w + r > n give you overlapping reads?
3. What are the limitations of quorum consistency?
4. How do you monitor staleness?
5. What are sloppy quorums and hinted handoff?

### T60 - Thu 18 Mar 2027 - Ch 5 (p184-197): Detecting concurrent writes (~13 pp)
1. Why does last-write-wins lose data?
2. Define 'happens-before' and 'concurrent'.
3. Walk through the shopping cart example.
4. How are siblings merged, and why are tombstones needed?
5. What are version vectors?

### T61 - Sun 21 Mar 2027 - Ch 6 (p199-206): Partitioning of key-value data (~8 pp)
1. Why partition at all?
2. Key-range partitioning: pros and cons.
3. Hash partitioning: what do you lose?
4. How does Cassandra's compound primary key compromise?
5. How can hot spots be relieved?

### T62 - Mon 22 Mar 2027 - Ch 6 (p206-209): Partitioning and secondary indexes (~4 pp)
1. What is a document-partitioned (local) index? What is scatter/gather?
2. What is a term-partitioned (global) index?
3. Why are global index updates often asynchronous?
4. Compare the tradeoffs.
5. In multi-tenant Dentafolio, what would partitioning by tenant_id look like?

### T63 - Tue 23 Mar 2027 - Ch 6 (p209-217): Rebalancing; request routing (~9 pp)
1. Why not use hash mod N?
2. How does a fixed number of partitions work?
3. What is dynamic partitioning?
4. What are the three request routing approaches, and what role does ZooKeeper play?
5. What is parallel query execution in MPP databases?

### T64 - Wed 24 Mar 2027 - Ch 7 (p221-231): The concept of a transaction; ACID (~10 pp)
1. Explain each ACID letter precisely as Kleppmann does.
2. Why does he say 'C' doesn't really belong in ACID?
3. What single-object operations do databases guarantee?
4. Why are multi-object transactions needed?
5. What are the pitfalls of retrying aborted transactions?

### T65 - Thu 25 Mar 2027 - Ch 7 (p233-237): Read committed (~5 pp)
1. What is a dirty read?
2. What is a dirty write?
3. How is read committed implemented (row locks, remembering the old value)?
4. What is Postgres's default isolation level?
5. Write a two-session example that read committed protects against.

### T66 - Sun 28 Mar 2027 - Ch 7 (p237-242): Snapshot isolation and repeatable read (~6 pp)
1. Explain read skew with the Alice bank example.
2. How does MVCC implement snapshot isolation (created_by / deleted_by txids)?
3. What are the visibility rules?
4. How do indexes work with MVCC?
5. Why is the naming (repeatable read vs. snapshot isolation) confusing?

### T67 - Mon 29 Mar 2027 - Ch 7 (p242-246): Preventing lost updates (~5 pp)
1. Describe a lost update scenario.
2. How do atomic write operations help?
3. When do you use SELECT ... FOR UPDATE?
4. How does automatic lost update detection work (Postgres repeatable read)?
5. What is compare-and-set?

### T68 - Tue 30 Mar 2027 - Ch 7 (p246-252): Write skew and phantoms (~7 pp)
1. Explain the doctors on-call example.
2. Characterize write skew in general.
3. Give the other examples (meeting room booking, usernames, double spending).
4. What are phantoms?
5. What does 'materializing conflicts' mean? Apply it to double-booking a dental chair in Dentafolio.

### T69 - Wed 31 Mar 2027 - Ch 7 (p251-266): Serializability - serial execution, 2PL, SSI (~15 pp)
1. When is actual serial execution practical?
2. How does two-phase locking work (shared and exclusive locks)?
3. What are predicate locks and index-range locks?
4. How does SSI detect conflicts (stale MVCC reads, writes affecting prior reads)?
5. Postgres SERIALIZABLE is SSI. When would you use it in Dentafolio or a payment system?

### T70 - Thu 01 Apr 2027 - Ch 8 (p273-282): Faults and partial failures; unreliable networks (~9 pp)
1. What is a partial failure?
2. How do cloud systems differ from supercomputers in handling faults?
3. Give examples of network faults in practice.
4. How do you detect faults?
5. How do you choose a timeout?

### T71 - Sun 04 Apr 2027 - Ch 8 (p282-287): Unbounded delays; sync vs. async networks (~5 pp)
1. Where does network queueing happen?
2. TCP vs. UDP in terms of delay.
3. Circuit-switched vs. packet-switched networks.
4. Why do datacenters use packet switching?
5. What are jitter-adaptive timeouts?

### T72 - Mon 05 Apr 2027 - Ch 8 (p287-299): Unreliable clocks (~12 pp)
1. Time-of-day clocks vs. monotonic clocks.
2. What are NTP's accuracy problems?
3. Why is last-write-wins with timestamps dangerous?
4. What are clock confidence intervals (Spanner TrueTime)?
5. How do process pauses (GC) break assumptions?

### T73 - Tue 06 Apr 2027 - Ch 8 (p300-310): Knowledge, truth and lies (~10 pp)
1. What does 'the truth is defined by the majority' mean?
2. How do fencing tokens protect a lock?
3. What are Byzantine faults?
4. Crash-stop vs. crash-recovery vs. Byzantine system models.
5. Safety vs. liveness properties.

### T74 - Wed 07 Apr 2027 - Ch 9 (p321-330): Consistency guarantees; what makes a system linearizable (~9 pp)
1. How do stronger guarantees relate to eventual consistency?
2. Define linearizability.
3. Linearizability vs. serializability.
4. Walk through the register example.
5. What is compare-and-set in this context?

### T75 - Thu 08 Apr 2027 - Ch 9 (p330-338): Relying on linearizability; implementing it (~8 pp)
1. Why do locks and leader election need linearizability?
2. How do uniqueness constraints depend on it?
3. Explain the cross-channel timing (image resizer) example.
4. Which replication methods are linearizable?
5. Why are quorums not necessarily linearizable?

### T76 - Sun 11 Apr 2027 - Ch 9 (p335-348): The cost of linearizability (CAP); ordering and causality; Lamport timestamps (~13 pp)
1. Why is CAP often misunderstood?
2. How do linearizability and network delays relate?
3. What is causal consistency?
4. How do Lamport timestamps work?
5. Why are Lamport timestamps not enough for uniqueness constraints?

### T77 - Mon 12 Apr 2027 - Ch 9 (p348-360): Total order broadcast; atomic commit and 2PC (~12 pp)
1. What properties does total order broadcast guarantee?
2. How do you build linearizable storage with total order broadcast?
3. Describe the two phases of 2PC.
4. What happens if the coordinator fails?
5. What is three-phase commit?

### T78 - Tue 13 Apr 2027 - Ch 9 (p360-373): Distributed transactions in practice; consensus; ZooKeeper (~13 pp)
1. What are the problems with XA transactions?
2. What properties must consensus satisfy?
3. How do epoch numbering and quorums work?
4. What are the limitations of consensus?
5. What is ZooKeeper used for?

### T79 - Wed 14 Apr 2027 - Ch 10 (p389-399): Batch processing with Unix tools (~10 pp)
1. Describe the log analysis pipeline.
2. Sorting vs. an in-memory hash table: when each?
3. What is the Unix philosophy?
4. Why is a uniform interface so powerful?
5. What does separating logic from wiring give you?

### T80 - Thu 15 Apr 2027 - Ch 10 (p399-411): MapReduce and distributed filesystems; joins (~12 pp)
1. How does HDFS work?
2. Describe MapReduce job execution.
3. How does a reduce-side sort-merge join work?
4. How do you handle skew?
5. What are map-side joins?

### T81 - Sun 18 Apr 2027 - Ch 10 (p411-431): Output of batch workflows; beyond MapReduce (~20 pp)
1. Describe outputs like search indexes and key-value stores.
2. What is the philosophy of batch outputs (immutability)?
3. Hadoop vs. MPP databases.
4. Why materialize intermediate state? What do dataflow engines change?
5. How does Pregel handle graph processing?

### T82 - Mon 19 Apr 2027 - Ch 11 (p439-451): Transmitting event streams (~12 pp)
1. What two questions distinguish messaging systems?
2. Direct messaging vs. message brokers.
3. Load balancing vs. fan-out for multiple consumers.
4. How do acknowledgments and redelivery work?
5. Partitioned logs (Kafka) vs. AMQP-style brokers.

### T83 - Tue 20 Apr 2027 - Ch 11 (p451-464): Databases and streams; CDC; event sourcing (~13 pp)
1. What is the dual-write problem?
2. What is change data capture?
3. What is log compaction?
4. What is event sourcing?
5. What are the advantages of immutable events? Connect to audit logging in Dentafolio.

### T84 - Wed 21 Apr 2027 - Ch 11 (p464-485): Processing streams (~21 pp)
1. What are the uses of stream processing?
2. Event time vs. processing time.
3. Describe the types of windows.
4. Describe the types of stream joins.
5. How is exactly-once achieved (microbatching, checkpointing, idempotence)?

### T85 - Thu 22 Apr 2027 - Ch 12 (p489-505): Data integration; unbundling databases (~16 pp)
1. What is derived data?
2. What is the lambda architecture, and why does he prefer unifying batch and stream?
3. What does 'unbundling databases' mean?
4. How do you compose data storage technologies?
5. What does observing derived state mean?

### T86 - Sun 25 Apr 2027 - Ch 12 (p515-533): Aiming for correctness (~18 pp)
1. What is the end-to-end argument?
2. How do operation identifiers give exactly-once semantics (payments!)?
3. How do you enforce uniqueness constraints with logs?
4. Timeliness vs. integrity.
5. What does 'trust, but verify' mean? Apply it to Paymob webhooks in Dentafolio.

### T87 - Mon 26 Apr 2027 - Ch 12 (p533-551): Doing the right thing (~18 pp)
1. What are the risks of predictive analytics (bias)?
2. Who is responsible and accountable for algorithmic decisions?
3. What are feedback loops?
4. What are the concerns about privacy and tracking?
5. What ethical obligations does Dentafolio have for patients' medical data?


## PostgreSQL 14 Internals (Egor Rogov, Postgres Professional, free PDF)

### T88 - Tue 27 Apr 2027 - Ch 1: Introduction - data organization, processes and memory, clients (~20 pp)
**Lab:** Find the data file of one Dentafolio table with pg_relation_filepath().  
1. What are the forks of a relation (main, fsm, vm)?
2. What is the page size, and what is TOAST for?
3. What is the postmaster, and what are backend processes?
4. Shared memory vs. local memory.
5. What did the lab show you about where your data physically lives?

### T89 - Wed 28 Apr 2027 - Ch 2: Isolation (~25 pp)
**Lab:** Reproduce a non-repeatable read in two psql sessions.  
1. Which anomalies does the SQL standard define?
2. How do Postgres isolation levels map to the standard?
3. What anomalies are possible under Read Committed in Postgres?
4. What happens under Repeatable Read when a conflicting update occurs?
5. Describe what you saw in the two-session lab.

### T90 - Thu 29 Apr 2027 - Ch 3: Pages and Tuples (~20 pp)
**Lab:** Use the pageinspect extension on a small test table.  
1. Describe the page layout (header, item pointers, free space, tuples, special space).
2. What do xmin and xmax in a tuple header mean?
3. What physically happens on INSERT, UPDATE and DELETE?
4. How do indexes reference tuples?
5. What did pageinspect show after an UPDATE?

### T91 - Sun 02 May 2027 - Ch 4: Snapshots (~15 pp)
1. What is a snapshot?
2. What are xmin, xmax and the xip list in a snapshot?
3. How does a transaction see its own changes?
4. What is the transaction horizon, and why does it matter for vacuum?
5. What is snapshot export used for?

### T92 - Mon 03 May 2027 - Ch 5: Page Pruning and HOT Updates (~15 pp)
**Lab:** Check n_tup_hot_upd vs. n_tup_upd for Dentafolio tables.  
1. What is page pruning?
2. What conditions allow a HOT update?
3. How does fillfactor affect HOT updates?
4. What is a HOT chain?
5. Which Dentafolio tables have a low HOT ratio, and why?

### T93 - Tue 04 May 2027 - Ch 6 (part 1): Vacuum - phases (~15 pp)
1. What does vacuum do?
2. Describe the phases (heap scan, index vacuuming, heap vacuuming, truncation).
3. What is the visibility map for?
4. How does analyze relate to vacuum?
5. How is VACUUM FULL different?

### T94 - Wed 05 May 2027 - Ch 6 (part 2): Autovacuum (~15 pp)
**Lab:** Query pg_stat_user_tables for dead tuples in Dentafolio.  
1. How do the autovacuum launcher and workers work?
2. What triggers autovacuum (thresholds and scale factors)?
3. How do you monitor vacuum?
4. How do you tune autovacuum per table?
5. Which Dentafolio tables have the most dead tuples?

### T95 - Thu 06 May 2027 - Ch 7: Freezing (~15 pp)
1. What is transaction ID wraparound?
2. What does freezing a tuple mean?
3. What settings control freezing?
4. What is an aggressive vacuum?
5. When would you freeze manually?

### T96 - Sun 09 May 2027 - Ch 9: Buffer Cache (~20 pp)
**Lab:** Check the cache hit ratio from pg_stat_database.  
1. How is the buffer cache designed (buffer descriptors, hash table)?
2. What happens on a cache hit vs. a miss?
3. How does clock-sweep eviction work?
4. What are ring buffers for bulk operations?
5. What is Dentafolio's cache hit ratio?

### T97 - Mon 10 May 2027 - Ch 10: Write-Ahead Log (~25 pp)
1. Why is WAL needed?
2. What is an LSN, and how is a WAL record structured?
3. What happens at a checkpoint?
4. How does crash recovery work?
5. What does the background writer do?

### T98 - Tue 11 May 2027 - Ch 12: Relation-Level Locks (~15 pp)
**Lab:** List which locks your last migration took; learn CREATE INDEX CONCURRENTLY.  
1. List the relation-level lock modes.
2. Which modes conflict with each other (basics of the matrix)?
3. Which locks do ALTER TABLE and SELECT take?
4. How does the wait queue work?
5. How do you run migrations safely on a live table?

### T99 - Wed 12 May 2027 - Ch 13 (part 1): Row-Level Locks (~15 pp)
1. List the row lock modes (FOR UPDATE, NO KEY UPDATE, SHARE, KEY SHARE).
2. Where are row locks stored (tuple xmax)?
3. What are multitransactions?
4. How does the wait queue for row locks work?
5. What do NOWAIT and SKIP LOCKED do?

### T100 - Thu 13 May 2027 - Ch 13 (part 2): Deadlocks (~10 pp)
**Lab:** Design a job queue for Dentafolio reminders using SKIP LOCKED.  
1. How is a deadlock detected?
2. What is deadlock_timeout?
3. How can two UPDATE statements deadlock?
4. How do you avoid deadlocks (consistent ordering)?
5. Describe your SKIP LOCKED job queue design.

### T101 - Sun 16 May 2027 - Ch 16: Query Execution Stages (~20 pp)
**Lab:** Run EXPLAIN on Dentafolio's slowest query.  
1. What are the stages (parse, rewrite, plan, execute)?
2. What are the extended protocol and prepared statements?
3. Generic vs. custom plans.
4. How is cost estimated (basics)?
5. What did EXPLAIN show for your slowest query?

### T102 - Mon 17 May 2027 - Ch 17: Statistics (~20 pp)
1. What are reltuples and relpages?
2. What are null fraction, distinct values and most common values?
3. How are histograms used?
4. What is correlation, and why does it matter for index scans?
5. What are extended statistics?

### T103 - Tue 18 May 2027 - Ch 18 + 20: Table Access Methods; Index Scans (~25 pp)
**Lab:** Compare a sequential scan vs. an index scan for patients filtered by tenant.  
1. How is a sequential scan costed?
2. How is an index scan costed, and how does correlation affect it?
3. When is an index-only scan possible (visibility map)?
4. How does a bitmap scan work?
5. What did your comparison show?

### T104 - Wed 19 May 2027 - Ch 21: Nested Loop (~15 pp)
1. How does a nested loop join work?
2. What is a parameterized join?
3. What does Memoize caching do?
4. How are anti-joins and semi-joins done?
5. Why can nested loops handle non-equi-joins?

### T105 - Thu 20 May 2027 - Ch 22: Hashing (~15 pp)
**Lab:** EXPLAIN ANALYZE a join and check its memory and batches.  
1. How does a one-pass hash join work?
2. How does a two-pass hash join (batches) work?
3. What role does work_mem play?
4. How does hash aggregation work?
5. What did your EXPLAIN ANALYZE show?

### T106 - Sun 23 May 2027 - Ch 25: B-tree (~20 pp)
**Lab:** Design an index for (tenant_id, appointment_date) queries.  
1. How is a B-tree structured in Postgres?
2. How do search and ordering work?
3. Why does column order matter in a multicolumn index?
4. What does INCLUDE (covering) do?
5. Which index did you design, and what did EXPLAIN show before vs. after?

### T107 - Mon 24 May 2027 - Ch 28: GIN (~20 pp)
**Lab:** Decide whether GIN / pg_trgm would help patient name search in Dentafolio.  
1. How is GIN structured?
2. How does full-text search use GIN?
3. How do you index jsonb?
4. What does fastupdate do?
5. What did you decide for patient name search, and why?

