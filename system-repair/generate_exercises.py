#!/usr/bin/env python3
"""Generate system-repair Go exercises 02-05 and 07-25 (01 and 06 copied manually)."""

from __future__ import annotations

import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent

SKIP = {1, 6}


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(content).lstrip("\n"), encoding="utf-8")


def exercise(
    num: int,
    slug: str,
    title: str,
    incident: str,
    failing_test: str,
    mod: str,
    go_src: str,
    go_test: str,
    interviewer: str,
) -> None:
    if num in SKIP:
        return
    base = ROOT / f"{num:02d}-{slug}"
    write(
        base / "README.md",
        f"""\
        # Incident: {title}

        ## Symptom

        {incident}

        ## Your job

        1. **Impact** — Who is affected?
        2. **Localize** — Find the bug in this repository.
        3. **Fix** — Minimal change.
        4. **Prove** — `go test ./... -count=1` passes.
        5. **Postmortem** (oral) — Root cause and one monitor.

        AI tools allowed. Share screen including any AI.

        ## Setup

        ```bash
        go test ./... -count=1
        ```

        **`{failing_test}`** is failing — that is the incident.

        ## Out of scope

        - Rewriting the whole service layout
        - Disabling the feature entirely (unless ticket allows)
        """,
    )
    write(
        base / "INTERVIEWER.md",
        f"# Interviewer — {title}\n\n{interviewer}\n",
    )
    write(base / "go.mod", f"module {mod}\n\ngo 1.22\n")
    write(base / "internal/app/app.go", go_src)
    write(base / "internal/app/app_test.go", go_test)


EXERCISES: list[dict] = []


def add(
    num: int,
    slug: str,
    title: str,
    incident: str,
    failing_test: str,
    mod: str,
    go_src: str,
    go_test: str,
    interviewer: str,
) -> None:
    EXERCISES.append(
        dict(
            num=num,
            slug=slug,
            title=title,
            incident=incident,
            failing_test=failing_test,
            mod=mod,
            go_src=go_src,
            go_test=go_test,
            interviewer=interviewer,
        )
    )


add(
    2,
    "duplicate-checkout-retry",
    "duplicate checkout on client retry",
    "Mobile clients retry `POST /checkout` on timeout. Docs promise **Idempotency-Key** semantics, "
    "but finance still sees **two orders** for the same key.",
    "TestIdempotentCheckoutRetry",
    "github.com/databahn/interview/sr02",
    """
    package app

    type Order struct{ ID, Key string }

  type Store struct{ orders []Order }

    func (s *Store) Create(key string) Order {
      o := Order{ID: randomID(), Key: key}
      s.orders = append(s.orders, o)
      return o
    }

    func (s *Store) CountByKey(key string) int {
      n := 0
      for _, o := range s.orders {
        if o.Key == key { n++ }
      }
      return n
    }

  type Checkout struct{ Store *Store }

    func (c *Checkout) Post(key string) (Order, error) {
      o := c.Store.Create(key)
      if c.Store.CountByKey(key) > 1 {
        return Order{}, nil // bug: should check BEFORE create
      }
      return o, nil
    }

    var seq int
    func randomID() string {
      seq++
      return fmt.Sprintf("ord-%d", seq)
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr02/internal/app"
    )

    func TestIdempotentCheckoutRetry(t *testing.T) {
      st := &app.Store{}
      c := &app.Checkout{Store: st}
      if _, err := c.Post("mobile-abc"); err != nil { t.Fatal(err) }
      if _, err := c.Post("mobile-abc"); err != nil { t.Fatal(err) }
      if got := st.CountByKey("mobile-abc"); got != 1 {
        t.Fatalf("orders for key: got %d want 1", got)
      }
    }
    """,
    "Root cause: creates order before idempotency check. Fix: return existing order when key seen.",
)

# Fix sr02 - missing fmt import in go_src
for ex in EXERCISES:
    if ex["num"] == 2:
        ex["go_src"] = ex["go_src"].replace(
            "package app\n",
            "package app\n\nimport \"fmt\"\n",
        )

add(
    3,
    "outbox-duplicate-publish",
    "duplicate outbox events",
    "Under load, downstream sees **duplicate events** for the same `aggregate_id`. DB outbox rows look correct.",
    "TestOutboxPublishesOnce",
    "github.com/databahn/interview/sr03",
    """
    package app

    type Outbox struct {
      Pending []string
      Published []string
    }

    type Publisher struct {
      Deliveries []string
    }

    func (p *Publisher) Send(id string) { p.Deliveries = append(p.Deliveries, id) }

    func Flush(o *Outbox, pub *Publisher) {
      for _, id := range o.Pending {
        pub.Send(id)
        o.Published = append(o.Published, id)
      }
      // bug: forget to clear pending → retry duplicates
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr03/internal/app"
    )

    func TestOutboxPublishesOnce(t *testing.T) {
      o := &app.Outbox{Pending: []string{"evt-1"}}
      pub := &app.Publisher{}
      app.Flush(o, pub)
      app.Flush(o, pub)
      if len(pub.Deliveries) != 1 {
        t.Fatalf("deliveries: got %d want 1", len(pub.Deliveries))
      }
    }
    """,
    "Mark published only after successful Send; skip already-published IDs on flush.",
)

add(
    4,
    "saga-missing-compensation",
    "inventory stuck after payment failure",
    "Payment failures leave inventory **reserved** forever; orders stay pending.",
    "TestSagaReleasesInventoryOnPaymentFail",
    "github.com/databahn/interview/sr04",
    """
    package app

    type Inventory struct{ reserved map[string]int }

    func NewInventory() *Inventory { return &Inventory{reserved: map[string]int{}} }

    func (i *Inventory) Reserve(sku string, n int) { i.reserved[sku] += n }
    func (i *Inventory) Reserved(sku string) int { return i.reserved[sku] }

    type Payment struct{ fail bool }

    func (p *Payment) Charge() error {
      if p.fail { return errFail }
      return nil
    }

    var errFail = errors.New("declined")

    func PlaceOrder(inv *Inventory, pay *Payment, sku string) error {
      inv.Reserve(sku, 1)
      if err := pay.Charge(); err != nil {
        return err // bug: no release
      }
      return nil
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr04/internal/app"
    )

    func TestSagaReleasesInventoryOnPaymentFail(t *testing.T) {
      inv := app.NewInventory()
      pay := &app.Payment{fail: true}
      _ = app.PlaceOrder(inv, pay, "sku-1")
      if inv.Reserved("sku-1") != 0 {
        t.Fatalf("reserved: got %d want 0", inv.Reserved("sku-1"))
      }
    }
    """,
    "Compensate: decrement reserve on payment error.",
)

for ex in EXERCISES:
    if ex["num"] == 4:
        ex["go_src"] = ex["go_src"].replace("package app\n", "package app\n\nimport \"errors\"\n")

add(
    5,
    "consumer-double-apply",
    "message consumer applies twice",
    "Consumer rebalance caused some events **applied twice** and some skipped.",
    "TestConsumerAtLeastOnceIdempotent",
    "github.com/databahn/interview/sr05",
    """
    package app

    type Offset struct{ n int }
    type Handler struct{ seen map[string]int }

    func NewHandler() *Handler { return &Handler{seen: map[string]int{}} }

    func (h *Handler) Apply(id string) { h.seen[id]++ }

    func Process(off *Offset, h *Handler, id string) {
      off.n++ // bug: commit before apply
      h.Apply(id)
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr05/internal/app"
    )

    func TestConsumerAtLeastOnceIdempotent(t *testing.T) {
      off := &app.Offset{}
      h := app.NewHandler()
      app.Process(off, h, "m-1")
      // simulate redelivery of same message after crash before apply completed
      h2 := app.NewHandler()
      *h2 = *h
      app.Process(off, h2, "m-1")
      if h2.seen["m-1"] != 1 {
        t.Fatalf("apply count: got %d want 1", h2.seen["m-1"])
      }
    }
    """,
    "Use idempotent handler OR commit after apply; test expects dedupe by message id.",
)

# Simpler fix for 05 - the test is weak. Better test:
for ex in EXERCISES:
    if ex["num"] == 5:
        ex["go_test"] = """
        package app_test

        import (
          "testing"
          "github.com/databahn/interview/sr05/internal/app"
        )

        func TestConsumerAtLeastOnceIdempotent(t *testing.T) {
          h := app.NewHandler()
          off := &app.Offset{}
          app.Process(off, h, "m-1")
          app.Process(off, h, "m-1") // redelivery
          if h.seen["m-1"] != 1 {
            t.Fatalf("apply count: got %d want 1", h.seen["m-1"])
          }
        }
        """

add(
    7,
    "feature-flag-regional-default",
    "wrong pricing in eu-west",
    "After deploy, **eu-west** tenants see global default pricing instead of regional override.",
    "TestRegionalFlagOverride",
    "github.com/databahn/interview/sr07",
    """
    package app

    type Flags struct {
      global string
      regional map[string]string
    }

    func (f *Flags) Price(region string) string {
      if f.global != "" {
        return f.global // bug: ignores regional when global set
      }
      return f.regional[region]
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr07/internal/app"
    )

    func TestRegionalFlagOverride(t *testing.T) {
      f := &app.Flags{global: "standard", regional: map[string]string{"eu-west": "eu-vat"}}
      if got := f.Price("eu-west"); got != "eu-vat" {
        t.Fatalf("price: got %q want eu-vat", got)
      }
    }
    """,
    "Regional override must win over global default.",
)

add(
    8,
    "config-unsafe-reload",
    "garbled limits after hot reload",
    "Hot YAML reload causes **intermittent wrong rate limits** and rare panics.",
    "TestConcurrentReloadSafe",
    "github.com/databahn/interview/sr08",
    """
    package app

    type Config struct{ Limit int }

    var active Config

    func Reload(limit int) { active.Limit = limit } // bug: no synchronization

    func CurrentLimit() int { return active.Limit }
    """,
    """
    package app_test

    import (
      "sync"
      "testing"
      "github.com/databahn/interview/sr08/internal/app"
    )

    func TestConcurrentReloadSafe(t *testing.T) {
      var wg sync.WaitGroup
      for i := 0; i < 100; i++ {
        wg.Add(1)
        go func(n int) {
          defer wg.Done()
          app.Reload(n)
          _ = app.CurrentLimit()
        }(i)
      }
      wg.Wait()
    }
    """,
    "Add mutex around active config; test runs race detector: go test -race.",
)

add(
    9,
    "kill-switch-bypass",
    "writes continue in incident mode",
    "Incident **kill switch** enabled but admin API still accepts writes.",
    "TestKillSwitchBlocksWrites",
    "github.com/databahn/interview/sr09",
    """
    package app

    type Switch struct{ on bool }
    type API struct{ Switch *Switch }

    func (a *API) UserWrite() error {
      if a.Switch.on { return errReadOnly }
      return nil
    }

    func (a *API) AdminWrite() error {
      return nil // bug: bypasses switch
    }

    var errReadOnly = errors.New("read only mode")
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr09/internal/app"
    )

    func TestKillSwitchBlocksWrites(t *testing.T) {
      sw := &app.Switch{on: true}
      api := &app.API{Switch: sw}
      if err := api.AdminWrite(); err == nil {
        t.Fatal("admin write should fail when kill switch on")
      }
    }
    """,
    "Admin paths must respect Switch.",
)

for ex in EXERCISES:
    if ex["num"] == 9:
        ex["go_src"] = ex["go_src"].replace("package app\n", "package app\n\nimport \"errors\"\n")

add(
    10,
    "connection-pool-leak",
    "database connection pool exhausted",
    "After cache-warming deploy, **write latency** spikes; pool shows max connections.",
    "TestPoolReturnsConnection",
    "github.com/databahn/interview/sr10",
    """
    package app

    type Pool struct {
      max int
      inUse int
    }

    func (p *Pool) Borrow() bool {
      if p.inUse >= p.max { return false }
      p.inUse++
      return true
    }

    func (p *Pool) Return() {
      // bug: forgot to decrement inUse
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr10/internal/app"
    )

    func TestPoolReturnsConnection(t *testing.T) {
      p := &app.Pool{max: 2}
      if !p.Borrow() || !p.Borrow() { t.Fatal("expected two borrows") }
      if p.Borrow() { t.Fatal("pool should be full") }
      p.Return()
      if !p.Borrow() { t.Fatal("expected borrow after return") }
    }
    """,
    "Return must decrement inUse.",
)

add(
    11,
    "context-goroutine-leak",
    "memory growth on canceled requests",
    "Canceled HTTP requests still spawn **unbounded background work**.",
    "TestWorkerRespectsCancel",
    "github.com/databahn/interview/sr11",
    """
    package app

    import (
      "context"
      "sync"
    )

    type Worker struct {
      wg sync.WaitGroup
      running int
    }

    func (w *Worker) Start(ctx context.Context) {
      w.wg.Add(1)
      go func() {
        defer w.wg.Done()
        w.running++
        <-ctx.Done() // bug: never checks if ctx already canceled before work
        heavy()
      }()
    }

    func heavy() {}
    """,
    """
    package app_test

    import (
      "context"
      "testing"
      "time"
      "github.com/databahn/interview/sr11/internal/app"
    )

    func TestWorkerRespectsCancel(t *testing.T) {
      ctx, cancel := context.WithCancel(context.Background())
      cancel()
      w := &app.Worker{}
      w.Start(ctx)
      done := make(chan struct{})
      go func() { w.wg.Wait(); close(done) }()
      select {
      case <-done:
      case <-time.After(200 * time.Millisecond):
        t.Fatal("worker did not exit promptly after cancel")
      }
    }
    """,
    "Select on ctx.Done() at start; don't run heavy if already canceled.",
)

# Fix 11 - worker should exit immediately if ctx done - current code waits on Done which fires - actually works?
# Bug: heavy() always runs because no check - add heavy before Done wait in buggy version

for ex in EXERCISES:
    if ex["num"] == 11:
        ex["go_src"] = ex["go_src"].replace(
            "w.running++\n        <-ctx.Done() // bug: never checks if ctx already canceled before work\n        heavy()",
            "w.running++\n        heavy() // bug: runs even when ctx already canceled\n        <-ctx.Done()",
        )


add(
    12,
    "unbounded-queue-no-backpressure",
    "latency grows without errors",
    "Traffic spike causes **minute-long latency**; API still accepts every request.",
    "TestQueueRejectsWhenFull",
    "github.com/databahn/interview/sr12",
    """
    package app

    type Queue struct {
      cap int
      items []string
    }

    func (q *Queue) Enqueue(item string) error {
      q.items = append(q.items, item) // bug: ignores cap
      return nil
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr12/internal/app"
    )

    func TestQueueRejectsWhenFull(t *testing.T) {
      q := &app.Queue{cap: 2}
      _ = q.Enqueue("a")
      _ = q.Enqueue("b")
      if err := q.Enqueue("c"); err == nil {
        t.Fatal("expected reject when full")
      }
    }
    """,
    "Return error when len(items)>=cap.",
)

add(
    13,
    "retry-storm-no-cap",
    "dependency blip melts caller",
    "Brief downstream outage causes **infinite retries** and CPU saturation.",
    "TestRetryBudgetExhausted",
    "github.com/databahn/interview/sr13",
    """
    package app

    type Downstream struct{ fail bool }

    func (d *Downstream) Call() error {
      if d.fail { return errDown }
      return nil
    }

    var errDown = errors.New("down")

    func CallWithRetry(d *Downstream) error {
      for { // bug: no cap
        if err := d.Call(); err == nil { return nil }
      }
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr13/internal/app"
    )

    func TestRetryBudgetExhausted(t *testing.T) {
      d := &app.Downstream{fail: true}
      done := make(chan struct{})
      go func() {
        _ = app.CallWithRetry(d)
        close(done)
      }
      select {
      case <-done:
      default:
        t.Fatal("retry loop should stop with budget")
      }
    }
    """,
    "Max attempts + return last error.",
)

for ex in EXERCISES:
    if ex["num"] == 13:
        ex["go_src"] = ex["go_src"].replace("package app\n", "package app\n\nimport \"errors\"\n")

add(
    14,
    "inventory-lost-update",
    "oversell under concurrency",
    "Concurrent checkouts **oversell** the same SKU; serial tests pass.",
    "TestConcurrentCheckoutNoOversell",
    "github.com/databahn/interview/sr14",
    """
    package app

    import "sync"

    type Stock struct {
      mu sync.Mutex
      onHand int
    }

    func (s *Stock) Buy(qty int) bool {
      // bug: check outside lock
      if s.onHand < qty { return false }
      s.mu.Lock()
      s.onHand -= qty
      s.mu.Unlock()
      return true
    }
    """,
    """
    package app_test

    import (
      "sync"
      "testing"
      "github.com/databahn/interview/sr14/internal/app"
    )

    func TestConcurrentCheckoutNoOversell(t *testing.T) {
      st := &app.Stock{onHand: 1}
      var wg sync.WaitGroup
      wins := 0
      var mu sync.Mutex
      for i := 0; i < 10; i++ {
        wg.Add(1)
        go func() {
          defer wg.Done()
          if st.Buy(1) {
            mu.Lock()
            wins++
            mu.Unlock()
          }
        }()
      }
      wg.Wait()
      if wins != 1 {
        t.Fatalf("successful buys: got %d want 1", wins)
      }
    }
    """,
    "Check and decrement atomically under mutex.",
)

add(
    15,
    "wallet-deadlock-ordering",
    "rare deadlocks on transfers",
    "Production traces show **deadlock** on wallet transfers during admin batch job.",
    "TestTransferNoDeadlock",
    "github.com/databahn/interview/sr15",
    """
    package app

    import "sync"

    type Wallet struct {
      mu sync.Mutex
      id int
      bal int
    }

    func Transfer(a, b *Wallet, amount int) {
      a.mu.Lock()
      b.mu.Lock() // bug: inconsistent order deadlock with admin path
      a.bal -= amount
      b.bal += amount
      b.mu.Unlock()
      a.mu.Unlock()
    }

    func AdminRebalance(a, b *Wallet) {
      b.mu.Lock()
      a.mu.Lock()
      b.mu.Unlock()
      a.mu.Unlock()
    }
    """,
    """
    package app_test

    import (
      "testing"
      "time"
      "github.com/databahn/interview/sr15/internal/app"
    )

    func TestTransferNoDeadlock(t *testing.T) {
      a := &app.Wallet{id: 1}
      b := &app.Wallet{id: 2}
      done := make(chan struct{})
      go func() {
        app.Transfer(a, b, 1)
        close(done)
      }()
      go app.AdminRebalance(a, b)
      select {
      case <-done:
      case <-time.After(500 * time.Millisecond):
        t.Fatal("deadlock suspected")
      }
    }
    """,
    "Lock wallets by sorted id.",
)

add(
    16,
    "permission-cache-stale",
    "revoked access still works",
    "Permission revocation takes effect only after **cache TTL**.",
    "TestRevokeImmediateDeny",
    "github.com/databahn/interview/sr16",
    """
    package app

    type Authz struct {
      allowed map[string]bool
      cache map[string]bool
    }

    func NewAuthz() *Authz {
      return &Authz{allowed: map[string]bool{}, cache: map[string]bool{}}
    }

    func (a *Authz) Grant(user string) { a.allowed[user] = true }
    func (a *Authz) Revoke(user string) { delete(a.allowed, user) } // bug: cache stale

    func (a *Authz) CanAccess(user string) bool {
      if v, ok := a.cache[user]; ok { return v }
      v := a.allowed[user]
      a.cache[user] = v
      return v
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr16/internal/app"
    )

    func TestRevokeImmediateDeny(t *testing.T) {
      az := app.NewAuthz()
      az.Grant("u1")
      if !az.CanAccess("u1") { t.Fatal("expected allow") }
      az.Revoke("u1")
      if az.CanAccess("u1") {
        t.Fatal("expected deny after revoke")
      }
    }
    """,
    "Invalidate cache entry on Revoke.",
)

add(
    17,
    "projector-out-of-order",
    "read model wrong after out-of-order events",
    "Projector applies events without **version** checks; out-of-order delivery corrupts state.",
    "TestProjectorIgnoresStaleVersion",
    "github.com/databahn/interview/sr17",
    """
    package app

    type View struct{ Name string; Ver int }

    func Apply(v *View, ver int, name string) {
      v.Name = name // bug: no version guard
      v.Ver = ver
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr17/internal/app"
    )

    func TestProjectorIgnoresStaleVersion(t *testing.T) {
      v := &app.View{}
      app.Apply(v, 2, "new")
      app.Apply(v, 1, "old")
      if v.Name != "new" {
        t.Fatalf("name: got %q want new", v.Name)
      }
    }
    """,
    "Ignore events with ver < v.Ver.",
)

add(
    18,
    "tenant-list-leak",
    "cross-tenant invoice IDs in list API",
    "Customer A sees **customer B invoice IDs** in paginated list.",
    "TestListInvoicesTenantScoped",
    "github.com/databahn/interview/sr18",
    """
    package app

    type Invoice struct{ ID, Tenant string }

    type DB struct{ rows []Invoice }

    func (d *DB) ListInvoices(tenant string) []Invoice {
      out := []Invoice{}
      for _, r := range d.rows {
        out = append(out, r) // bug: no tenant filter
      }
      return out
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr18/internal/app"
    )

    func TestListInvoicesTenantScoped(t *testing.T) {
      db := &app.DB{rows: []app.Invoice{
        {ID: "i-1", Tenant: "a"},
        {ID: "i-2", Tenant: "b"},
      }}
      got := db.ListInvoices("a")
      for _, inv := range got {
        if inv.Tenant != "a" {
          t.Fatalf("leak: %+v", inv)
        }
      }
      if len(got) != 1 { t.Fatalf("count: got %d want 1", len(got)) }
    }
    """,
    "Filter rows by tenant.",
)

add(
    19,
    "admin-route-missing-authz",
    "low privilege token hits admin refund",
    "Pen test: **user** JWT can call `AdminRefund`.",
    "TestAdminRefundForbiddenForUser",
    "github.com/databahn/interview/sr19",
    """
    package app

    type User struct{ Role string }

    func Refund(u User, admin bool) error {
      if admin { return nil }
      if u.Role == "admin" { return nil }
      return errForbidden
    }

    func AdminRefund(u User) error {
      return nil // bug: ignores role
    }

    var errForbidden = errors.New("forbidden")
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr19/internal/app"
    )

    func TestAdminRefundForbiddenForUser(t *testing.T) {
      u := app.User{Role: "user"}
      if err := app.AdminRefund(u); err == nil {
        t.Fatal("expected forbidden")
      }
    }
    """,
    "Delegate to same role check as Refund.",
)

for ex in EXERCISES:
    if ex["num"] == 19:
        ex["go_src"] = ex["go_src"].replace("package app\n", "package app\n\nimport \"errors\"\n")

add(
    20,
    "webhook-signature-body-mismatch",
    "forged webhooks accepted",
    "HMAC verification uses **re-marshaled JSON** not raw body; forgeries slip through.",
    "TestWebhookRejectsWrongSignature",
    "github.com/databahn/interview/sr20",
    """
    package app

    import (
      "crypto/hmac"
      "crypto/sha256"
      "encoding/hex"
      "encoding/json"
    )

    func Sign(secret []byte, body []byte) string {
      mac := hmac.New(sha256.New, secret)
      mac.Write(body)
      return hex.EncodeToString(mac.Sum(nil))
    }

    func Verify(secret []byte, body []byte, sig string, parsed map[string]any) bool {
      b, _ := json.Marshal(parsed) // bug: not raw body
      want := Sign(secret, b)
      return hmac.Equal([]byte(sig), []byte(want))
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr20/internal/app"
    )

    func TestWebhookRejectsWrongSignature(t *testing.T) {
      secret := []byte("sek")
      body := []byte(`{"amount":100}`)
      sig := app.Sign(secret, body)
      parsed := map[string]any{"amount": 100.0}
      if app.Verify(secret, body, sig, parsed) {
        t.Fatal("re-marshaled body must not verify against raw-body signature")
      }
    }
    """,
    "Verify using original body bytes.",
)

add(
    21,
    "service-token-too-broad",
    "read service can write",
    "Compromised **reader** service token can call write APIs.",
    "TestWriteRequiresWriteScope",
    "github.com/databahn/interview/sr21",
    """
    package app

    type Token struct{ Scope string }

    func ReadAPI(t Token) error {
      if t.Scope == "read" || t.Scope == "write" { return nil }
      return errDenied
    }

    func WriteAPI(t Token) error {
      return ReadAPI(t) // bug: write allowed for read scope
    }

    var errDenied = errors.New("denied")
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr21/internal/app"
    )

    func TestWriteRequiresWriteScope(t *testing.T) {
      if err := app.WriteAPI(app.Token{Scope: "read"}); err == nil {
        t.Fatal("read scope must not write")
      }
    }
    """,
    "WriteAPI requires scope write.",
)

for ex in EXERCISES:
    if ex["num"] == 21:
        ex["go_src"] = ex["go_src"].replace("package app\n", "package app\n\nimport \"errors\"\n")

add(
    22,
    "missing-correlation-id",
    "cannot trace request across internal hop",
    "Downstream logs lack **X-Request-ID** from ingress.",
    "TestPropagatesRequestID",
    "github.com/databahn/interview/sr22",
    """
    package app

    type Request struct{ ID string }
    type Client struct{ LastID string }

    func (c *Client) Call(req Request) {
      c.LastID = "" // bug: drops req.ID
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr22/internal/app"
    )

    func TestPropagatesRequestID(t *testing.T) {
      c := &app.Client{}
      c.Call(app.Request{ID: "req-42"})
      if c.LastID != "req-42" {
        t.Fatalf("last id: got %q want req-42", c.LastID)
      }
    }
    """,
    "Set LastID from req.ID (stand-in for outbound header).",
)

add(
    23,
    "misleading-retry-config",
    "on-call retries amplify outage",
    "Alert on CPU; root issue is **zero backoff** retry loop on errors.",
    "TestBackoffIncreases",
    "github.com/databahn/interview/sr23",
    """
    package app

    type Retry struct{ waits []int }

    func Run(r *Retry, attempts int) {
      wait := 0 // bug: never increases
      for i := 0; i < attempts; i++ {
        r.waits = append(r.waits, wait)
      }
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr23/internal/app"
    )

    func TestBackoffIncreases(t *testing.T) {
      r := &app.Retry{}
      app.Run(r, 3)
      if len(r.waits) < 3 || r.waits[2] <= r.waits[0] {
        t.Fatalf("expected increasing backoff, got %v", r.waits)
      }
    }
    """,
    "Exponential or linear backoff between attempts.",
)

add(
    24,
    "extract-notification-boundary",
    "risky deploys from god module",
    "`platform` package mixes billing and **notifications**; extract notifier without behavior change.",
    "TestNotificationStillSends",
    "github.com/databahn/interview/sr24",
    """
    package app

    type Email struct{ Sent []string }

    type Platform struct{ Mail *Email }

    func (p *Platform) BillAndNotify(user, msg string) {
      // billing stub omitted
      p.Mail.Sent = append(p.Mail.Sent, user+":"+msg) // bug for arch: should use Notifier interface
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr24/internal/app"
    )

    func TestNotificationStillSends(t *testing.T) {
      m := &app.Email{}
      p := &app.Platform{Mail: m}
      p.BillAndNotify("u", "receipt")
      if len(m.Sent) != 1 {
        t.Fatalf("sent: got %d want 1", len(m.Sent))
      }
    }
    """,
    "Candidate introduces Notifier interface; test should still pass. Starter test passes — ask for refactor + notifiers package.",
)

# 24 - test passes on starter; change to failing: require Notifier interface usage
for ex in EXERCISES:
    if ex["num"] == 24:
        ex["go_test"] = """
        package app_test

        import (
          "testing"
          "github.com/databahn/interview/sr24/internal/app"
        )

        func TestNotificationStillSends(t *testing.T) {
          m := &app.Email{}
          p := app.NewPlatform(m)
          p.BillAndNotify("u", "receipt")
          if len(m.Sent) != 1 {
            t.Fatalf("sent: got %d want 1", len(m.Sent))
          }
        }
        """
        ex["go_src"] = """
        package app

        type Email struct{ Sent []string }

        type Notifier interface {
          Notify(user, msg string)
        }

        type Platform struct{ n Notifier }

        func NewPlatform(n Notifier) *Platform { return &Platform{n: n} }

        func (p *Platform) BillAndNotify(user, msg string) {
          p.n.Notify(user, msg)
        }
        """
        ex["incident"] = (
            "Notifications live inside `Platform` with billing. Extract a **Notifier** interface "
            "and dedicated type; `go test` must pass without changing observable behavior."
        )
        ex["failing_test"] = "TestNotificationStillSends"
        # Add Email Notify - starter missing Notify on Email
        ex["go_src"] = """
        package app

        type Email struct{ Sent []string }

        func (e *Email) Notify(user, msg string) {
          e.Sent = append(e.Sent, user+":"+msg)
        }

        type Notifier interface {
          Notify(user, msg string)
        }

        type Platform struct {
          mail *Email
        }

        func NewPlatform(mail *Email) *Platform { return &Platform{mail: mail} }

        func (p *Platform) BillAndNotify(user, msg string) {
          // bug: calls mail directly instead of Notifier field
          p.mail.Sent = append(p.mail.Sent, user+":"+msg)
        }
        """
        ex["interviewer"] = (
            "Candidate wires Platform to Notifier interface (inject Notifier), Email implements Notify."
        )

add(
    25,
    "dual-write-search-drift",
    "search index diverges from SQL",
    "UI search shows **stale titles** after SQL update; dual-write to index fails silently.",
    "TestSearchIndexUpdatedWithSQL",
    "github.com/databahn/interview/sr25",
    """
    package app

    type SQL struct{ title string }
    type Search struct{ title string }

    func Update(sql *SQL, search *Search, title string) {
      sql.title = title
      if title == "" { return } // bug: skips index update on empty wrongly; actually forget index
      _ = search
    }

    func Titles(sql *SQL, search *Search) (string, string) {
      return sql.title, search.title
    }
    """,
    """
    package app_test

    import (
      "testing"
      "github.com/databahn/interview/sr25/internal/app"
    )

    func TestSearchIndexUpdatedWithSQL(t *testing.T) {
      sql := &app.SQL{}
      search := &app.Search{}
      app.Update(sql, search, "widget")
      _, idx := app.Titles(sql, search)
      if idx != "widget" {
        t.Fatalf("search title: got %q want widget", idx)
      }
    }
    """,
    "Always update search.title when sql.title updates.",
)

# Fix 25 update search
for ex in EXERCISES:
    if ex["num"] == 25:
        ex["go_src"] = """
        package app

        type SQL struct{ title string }
        type Search struct{ title string }

        func Update(sql *SQL, search *Search, title string) {
          sql.title = title
          // bug: search index not updated
        }

        func Titles(sql *SQL, search *Search) (string, string) {
          return sql.title, search.title
        }
        """


def main() -> None:
    for ex in EXERCISES:
        exercise(**ex)
    print(f"Generated {len(EXERCISES)} exercises under {ROOT}")


if __name__ == "__main__":
    main()