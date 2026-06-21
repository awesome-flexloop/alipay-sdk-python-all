#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityBaseInfo import ActivityBaseInfo
from alipay.aop.api.domain.PaymentVoucherBelongMerchantInfo import PaymentVoucherBelongMerchantInfo
from alipay.aop.api.domain.PaymentVoucherBudgetInfo import PaymentVoucherBudgetInfo
from alipay.aop.api.domain.PaymentVoucherDisplayInfo import PaymentVoucherDisplayInfo
from alipay.aop.api.domain.PaymentVoucherSendRule import PaymentVoucherSendRule
from alipay.aop.api.domain.PaymentVoucherUseRule import PaymentVoucherUseRule
from alipay.aop.api.domain.VoucherAvailableScopeInfo import VoucherAvailableScopeInfo
from alipay.aop.api.domain.VoucherBudgetSupplyInfo import VoucherBudgetSupplyInfo
from alipay.aop.api.domain.VoucherCustomerGuideInfo import VoucherCustomerGuideInfo
from alipay.aop.api.domain.VoucherDeductInfo import VoucherDeductInfo
from alipay.aop.api.domain.VoucherDisplayPatternInfo import VoucherDisplayPatternInfo
from alipay.aop.api.domain.VoucherSendModeInfo import VoucherSendModeInfo
from alipay.aop.api.domain.VoucherUseRuleInfo import VoucherUseRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityVoucherCreateModel(AlipayModel):
    activity_base_info: Optional[ActivityBaseInfo] = None
    activity_name: Optional[str] = None
    belong_merchant_info: Optional[PaymentVoucherBelongMerchantInfo] = None
    merchant_access_mode: Optional[str] = None
    out_biz_no: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    voucher_available_scope_info: Optional[VoucherAvailableScopeInfo] = None
    voucher_budget_info: Optional[PaymentVoucherBudgetInfo] = None
    voucher_budget_supply_info: Optional[VoucherBudgetSupplyInfo] = None
    voucher_customer_guide_info: Optional[VoucherCustomerGuideInfo] = None
    voucher_deduct_info: Optional[VoucherDeductInfo] = None
    voucher_display_info: Optional[PaymentVoucherDisplayInfo] = None
    voucher_display_pattern_info: Optional[VoucherDisplayPatternInfo] = None
    voucher_send_mode_info: Optional[VoucherSendModeInfo] = None
    voucher_send_rule: Optional[PaymentVoucherSendRule] = None
    voucher_type: Optional[str] = None
    voucher_use_rule: Optional[PaymentVoucherUseRule] = None
    voucher_use_rule_info: Optional[VoucherUseRuleInfo] = None
