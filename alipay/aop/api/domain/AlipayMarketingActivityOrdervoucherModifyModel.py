#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityBaseInfo import ActivityBaseInfo
from alipay.aop.api.domain.CustomerGuideModify import CustomerGuideModify
from alipay.aop.api.domain.VoucherAvailableScopeInfo import VoucherAvailableScopeInfo
from alipay.aop.api.domain.VoucherCustomerGuideInfo import VoucherCustomerGuideInfo
from alipay.aop.api.domain.VoucherDisplayInfoModify import VoucherDisplayInfoModify
from alipay.aop.api.domain.VoucherDisplayPatternInfo import VoucherDisplayPatternInfo
from alipay.aop.api.domain.VoucherSendModeInfo import VoucherSendModeInfo
from alipay.aop.api.domain.VoucherSendRuleDetailModify import VoucherSendRuleDetailModify
from alipay.aop.api.domain.VoucherUseRuleInfo import VoucherUseRuleInfo
from alipay.aop.api.domain.VoucherUseRuleModify import VoucherUseRuleModify
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityOrdervoucherModifyModel(AlipayModel):
    activity_base_info: Optional[ActivityBaseInfo] = None
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    customer_guide: Optional[CustomerGuideModify] = None
    merchant_access_mode: Optional[str] = None
    out_biz_no: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    voucher_available_scope_info: Optional[VoucherAvailableScopeInfo] = None
    voucher_available_scope_modify_type: Optional[str] = None
    voucher_customer_guide_info: Optional[VoucherCustomerGuideInfo] = None
    voucher_display_info: Optional[VoucherDisplayInfoModify] = None
    voucher_display_pattern_info: Optional[VoucherDisplayPatternInfo] = None
    voucher_send_mode_info: Optional[VoucherSendModeInfo] = None
    voucher_send_rule: Optional[VoucherSendRuleDetailModify] = None
    voucher_use_rule: Optional[VoucherUseRuleModify] = None
    voucher_use_rule_info: Optional[VoucherUseRuleInfo] = None
