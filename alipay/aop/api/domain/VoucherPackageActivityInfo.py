#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityBaseInfo import ActivityBaseInfo
from alipay.aop.api.domain.VoucherAvailableScopeInfo import VoucherAvailableScopeInfo
from alipay.aop.api.domain.VoucherDeductInfo import VoucherDeductInfo
from alipay.aop.api.domain.VoucherDisplayPatternInfo import VoucherDisplayPatternInfo
from alipay.aop.api.domain.VoucherSendModeInfo import VoucherSendModeInfo
from alipay.aop.api.domain.VoucherUseRuleInfo import VoucherUseRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherPackageActivityInfo(AlipayModel):
    activity_base_info: Optional[ActivityBaseInfo] = None
    voucher_available_scope_info: Optional[VoucherAvailableScopeInfo] = None
    voucher_deduct_info: Optional[VoucherDeductInfo] = None
    voucher_display_pattern_info: Optional[VoucherDisplayPatternInfo] = None
    voucher_send_mode_info: Optional[VoucherSendModeInfo] = None
    voucher_use_rule_info: Optional[VoucherUseRuleInfo] = None
