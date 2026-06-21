#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemActivityModifyBaseInfo import AppItemActivityModifyBaseInfo
from alipay.aop.api.domain.AppItemVoucherModifyAvailableScopeInfo import AppItemVoucherModifyAvailableScopeInfo
from alipay.aop.api.domain.AppItemVoucherModifyDisplayPatternInfo import AppItemVoucherModifyDisplayPatternInfo
from alipay.aop.api.domain.AppItemVoucherModifySendModeInfo import AppItemVoucherModifySendModeInfo
from alipay.aop.api.domain.AppItemVoucherModifyUseRuleInfo import AppItemVoucherModifyUseRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingToolActivityAppitemvoucherModifyModel(AlipayModel):
    app_item_activity_base_info: Optional[AppItemActivityModifyBaseInfo] = None
    app_item_voucher_available_scope_info: Optional[AppItemVoucherModifyAvailableScopeInfo] = None
    app_item_voucher_display_pattern_info: Optional[AppItemVoucherModifyDisplayPatternInfo] = None
    app_item_voucher_send_mode_info: Optional[AppItemVoucherModifySendModeInfo] = None
    app_item_voucher_use_rule_info: Optional[AppItemVoucherModifyUseRuleInfo] = None
    out_biz_no: Optional[str] = None
