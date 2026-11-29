/**
 * Chốt chặn chi phí THÁNG cho cả tài khoản Google Ads (Google Ads Script).
 * Dán vào: Công cụ -> Tập lệnh -> Tập lệnh mới. Cấp quyền, đặt lịch chạy MỖI GIỜ.
 * Mặc định DRY_RUN = true (chỉ ghi nhật ký, không tạm dừng gì). Chạy thử xong mới đặt false.
 */
var CONFIG = {
  EMAIL: 'THAY-BANG-EMAIL-CUA-BAN@gmail.com',
  WARN_AT: 6000000,          // gửi email cảnh báo (mỗi ngày một lần lúc WARN_HOUR)
  PAUSE_AT: 7500000,         // tạm dừng toàn bộ chiến dịch đang bật
  WARN_HOUR: 9,              // giờ Việt Nam gửi cảnh báo hằng ngày
  TIMEZONE: 'Asia/Ho_Chi_Minh',
  LABEL: 'GUARD_PAUSED',
  DRY_RUN: true
};

// Hàm thuần: quyết định hành động. Dễ kiểm thử.
function decide(cost, hour, hasLabeledPaused, cfg) {
  if (cost >= cfg.PAUSE_AT) return 'PAUSE';
  if (hasLabeledPaused && cost < cfg.PAUSE_AT) return 'RESUME';
  if (cost >= cfg.WARN_AT && hour === cfg.WARN_HOUR) return 'WARN';
  return 'NONE';
}

function main() {
  var cfg = CONFIG;
  var cost = AdsApp.currentAccount().getStatsFor('THIS_MONTH').getCost();
  var hour = parseInt(Utilities.formatDate(new Date(), cfg.TIMEZONE, 'H'), 10);

  if (!AdsApp.labels().withCondition("Name = '" + cfg.LABEL + "'").get().hasNext()) {
    if (!cfg.DRY_RUN) AdsApp.createLabel(cfg.LABEL);
  }
  var labeled = [];
  var it = AdsApp.campaigns().withCondition("LabelNames CONTAINS_ANY ['" + cfg.LABEL + "']").get();
  while (it.hasNext()) labeled.push(it.next());
  var pausedByGuard = labeled.filter(function (c) { return c.isPaused(); });

  var action = decide(cost, hour, pausedByGuard.length > 0, cfg);
  Logger.log('Chi phí tháng này: ' + cost + ' | giờ: ' + hour + ' | hành động: ' + action + (cfg.DRY_RUN ? ' (CHẠY THỬ)' : ''));

  if (action === 'PAUSE') {
    var names = [];
    var en = AdsApp.campaigns().withCondition('Status = ENABLED').get();
    while (en.hasNext()) {
      var c = en.next();
      names.push(c.getName());
      if (!cfg.DRY_RUN) { c.applyLabel(cfg.LABEL); c.pause(); }
    }
    if (names.length) {
      notify(cfg, 'Google Ads: ĐÃ TẠM DỪNG vì chi phí tháng đạt ' + cost,
        'Chi phí tháng này: ' + cost + ' (ngưỡng ' + cfg.PAUSE_AT + ').\nChiến dịch tạm dừng: ' + names.join(', ') +
        '\nHệ thống sẽ tự bật lại các chiến dịch này sang tháng mới.');
    }
  } else if (action === 'RESUME') {
    var back = [];
    pausedByGuard.forEach(function (c) {
      back.push(c.getName());
      if (!cfg.DRY_RUN) { c.enable(); c.removeLabel(cfg.LABEL); }
    });
    notify(cfg, 'Google Ads: đã bật lại chiến dịch sang tháng mới',
      'Chi phí tháng này: ' + cost + '.\nChiến dịch bật lại: ' + back.join(', '));
  } else if (action === 'WARN') {
    notify(cfg, 'Google Ads: chi phí tháng đã đạt ' + cost,
      'Chi phí tháng này: ' + cost + ' (cảnh báo ' + cfg.WARN_AT + ', sẽ tạm dừng ở ' + cfg.PAUSE_AT + ').');
  }
}

function notify(cfg, subject, body) {
  if (cfg.DRY_RUN) { Logger.log('[CHẠY THỬ] Email: ' + subject + ' | ' + body); return; }
  MailApp.sendEmail(cfg.EMAIL, subject, body);
}

if (typeof module !== 'undefined') module.exports = { decide: decide, CONFIG: CONFIG };
