#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityBaseInfo import ActivityBaseInfo
from alipay.aop.api.domain.PaymentVoucherUseRuleModify import PaymentVoucherUseRuleModify
from alipay.aop.api.domain.VoucherAvailableScopeInfo import VoucherAvailableScopeInfo
from alipay.aop.api.domain.VoucherSendModeInfo import VoucherSendModeInfo
from alipay.aop.api.domain.VoucherUseRuleInfo import VoucherUseRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityVoucherModifyModel(AlipayModel):
    activity_base_info: Optional[ActivityBaseInfo] = None
    activity_id: Optional[str] = None
    merchant_access_mode: Optional[str] = None
    out_biz_no: Optional[str] = None
    publish_end_time: Optional[str] = None
    voucher_available_scope_info: Optional[VoucherAvailableScopeInfo] = None
    voucher_send_mode_info: Optional[VoucherSendModeInfo] = None
    voucher_use_rule: Optional[PaymentVoucherUseRuleModify] = None
    voucher_use_rule_info: Optional[VoucherUseRuleInfo] = None
