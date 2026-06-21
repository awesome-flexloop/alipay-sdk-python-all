#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityBaseInfo import ActivityBaseInfo
from alipay.aop.api.domain.BelongMerchantInfo import BelongMerchantInfo
from alipay.aop.api.domain.CustomerGuide import CustomerGuide
from alipay.aop.api.domain.VoucherAvailableScopeInfo import VoucherAvailableScopeInfo
from alipay.aop.api.domain.VoucherCustomerGuideInfo import VoucherCustomerGuideInfo
from alipay.aop.api.domain.VoucherDeductInfo import VoucherDeductInfo
from alipay.aop.api.domain.VoucherDisplayInfo import VoucherDisplayInfo
from alipay.aop.api.domain.VoucherDisplayPatternInfo import VoucherDisplayPatternInfo
from alipay.aop.api.domain.VoucherSendModeInfo import VoucherSendModeInfo
from alipay.aop.api.domain.VoucherSendRuleDetail import VoucherSendRuleDetail
from alipay.aop.api.domain.VoucherUseRule import VoucherUseRule
from alipay.aop.api.domain.VoucherUseRuleInfo import VoucherUseRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityOrdervoucherCreateModel(AlipayModel):
    activity_base_info: Optional[ActivityBaseInfo] = None
    activity_name: Optional[str] = None
    belong_merchant_info: Optional[BelongMerchantInfo] = None
    biz_tag: Optional[str] = None
    code_mode: Optional[str] = None
    customer_guide: Optional[CustomerGuide] = None
    merchant_access_mode: Optional[str] = None
    out_biz_no: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    voucher_available_scope_info: Optional[VoucherAvailableScopeInfo] = None
    voucher_customer_guide_info: Optional[VoucherCustomerGuideInfo] = None
    voucher_deduct_info: Optional[VoucherDeductInfo] = None
    voucher_display_info: Optional[VoucherDisplayInfo] = None
    voucher_display_pattern_info: Optional[VoucherDisplayPatternInfo] = None
    voucher_send_mode_info: Optional[VoucherSendModeInfo] = None
    voucher_send_rule: Optional[VoucherSendRuleDetail] = None
    voucher_type: Optional[str] = None
    voucher_use_rule: Optional[VoucherUseRule] = None
    voucher_use_rule_info: Optional[VoucherUseRuleInfo] = None
