const assert = require('assert');
const { decide, CONFIG } = require('../budget-guard.js');
const c = CONFIG;
assert.strictEqual(decide(1000000, 9, false, c), 'NONE');
assert.strictEqual(decide(5999999, 9, false, c), 'NONE');
assert.strictEqual(decide(6000000, 9, false, c), 'WARN');
assert.strictEqual(decide(6000000, 10, false, c), 'NONE');   // chỉ cảnh báo lúc 9 giờ
assert.strictEqual(decide(7500000, 3, false, c), 'PAUSE');
assert.strictEqual(decide(9000000, 9, false, c), 'PAUSE');
assert.strictEqual(decide(7499999, 9, true, c), 'RESUME');   // có chiến dịch do guard dừng, chi phí đã reset
assert.strictEqual(decide(100, 9, true, c), 'RESUME');
assert.strictEqual(decide(7600000, 9, true, c), 'PAUSE');    // vẫn vượt: không bật lại
// kiểm thử luồng main() với đối tượng giả, chạy trong môi trường vm riêng
const vm = require('vm');
const fs = require('fs');
const src = fs.readFileSync(__dirname + '/../budget-guard.js', 'utf8');
function run(cost, enabled, labeled, dry) {
  const log = { paused: [], enabled: [], mails: [] };
  const camp = (n, p) => ({ getName: () => n, isPaused: () => p,
    pause() { log.paused.push(n); }, enable() { log.enabled.push(n); }, applyLabel() {}, removeLabel() {} });
  const iter = (arr) => { let i = 0; return { hasNext: () => i < arr.length, next: () => arr[i++] }; };
  const sandbox = {
    Logger: { log() {} }, Utilities: { formatDate: () => '9' },
    MailApp: { sendEmail: (...a) => log.mails.push(a) },
    AdsApp: {
      currentAccount: () => ({ getStatsFor: () => ({ getCost: () => cost }) }),
      labels: () => ({ withCondition: () => ({ get: () => iter([{}]) }) }),
      createLabel() {},
      campaigns: () => ({ withCondition: (q) => ({ get: () => iter(/LabelNames/.test(q) ? labeled.map(x => camp(x[0], x[1])) : enabled.map(n => camp(n, false))) }) })
    }
  };
  vm.createContext(sandbox);
  vm.runInContext(src + '\nCONFIG.DRY_RUN=' + dry + '; CONFIG.EMAIL="x@y.z"; main();', sandbox);
  return log;
}
let r = run(8000000, ['A', 'B'], [], false);
assert.deepStrictEqual(r.paused, ['A', 'B']); assert.strictEqual(r.mails.length, 1);
r = run(8000000, ['A', 'B'], [], true);
assert.deepStrictEqual(r.paused, []); assert.strictEqual(r.mails.length, 0);   // chạy thử: không làm gì
r = run(100, [], [['A', true]], false);
assert.deepStrictEqual(r.enabled, ['A']); assert.strictEqual(r.mails.length, 1);  // sang tháng mới: bật lại
r = run(100, [], [['A', false]], false);
assert.deepStrictEqual(r.enabled, []);                                              // đã bật rồi: không đụng
r = run(1000000, ['A'], [], false);
assert.deepStrictEqual(r.paused, []); assert.strictEqual(r.mails.length, 0);
console.log('Tất cả kiểm thử đạt');
