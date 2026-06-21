#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityBaseInfo import ActivityBaseInfo
from alipay.aop.api.domain.CommonVoucherDisplayLiteInfo import CommonVoucherDisplayLiteInfo
from alipay.aop.api.domain.CommonVoucherUseRuleLiteInfo import CommonVoucherUseRuleLiteInfo
from alipay.aop.api.domain.UserVoucherBaseInfo import UserVoucherBaseInfo
from alipay.aop.api.domain.VoucherAvailableScopeInfo import VoucherAvailableScopeInfo
from alipay.aop.api.domain.VoucherCustomerGuideInfo import VoucherCustomerGuideInfo
from alipay.aop.api.domain.VoucherDeductInfo import VoucherDeductInfo
from alipay.aop.api.domain.VoucherDisplayPatternInfo import VoucherDisplayPatternInfo
from alipay.aop.api.domain.VoucherSendModeInfo import VoucherSendModeInfo
from alipay.aop.api.domain.VoucherUseRuleInfo import VoucherUseRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserVoucherInfo(AlipayModel):
    activity_base_info: Optional[ActivityBaseInfo] = None
    activity_id: Optional[str] = None
    available_begin_time: Optional[str] = None
    available_end_time: Optional[str] = None
    belong_merchant_id: Optional[str] = None
    create_time: Optional[str] = None
    user_voucher_base_info: Optional[UserVoucherBaseInfo] = None
    voucher_available_scope_info: Optional[VoucherAvailableScopeInfo] = None
    voucher_customer_guide_info: Optional[VoucherCustomerGuideInfo] = None
    voucher_deduct_info: Optional[VoucherDeductInfo] = None
    voucher_display_lite_info: Optional[CommonVoucherDisplayLiteInfo] = None
    voucher_display_pattern_info: Optional[VoucherDisplayPatternInfo] = None
    voucher_id: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_send_mode_info: Optional[VoucherSendModeInfo] = None
    voucher_status: Optional[str] = None
    voucher_type: Optional[str] = None
    voucher_use_rule_info: Optional[VoucherUseRuleInfo] = None
    voucher_use_rule_lite_info: Optional[CommonVoucherUseRuleLiteInfo] = None
