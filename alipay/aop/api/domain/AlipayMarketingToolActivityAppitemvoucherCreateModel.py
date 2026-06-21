#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemActivityBaseInfo import AppItemActivityBaseInfo
from alipay.aop.api.domain.AppItemVoucherAvailableScopeInfo import AppItemVoucherAvailableScopeInfo
from alipay.aop.api.domain.AppItemVoucherBudgetSupplyInfo import AppItemVoucherBudgetSupplyInfo
from alipay.aop.api.domain.AppItemVoucherCustomerGuideInfo import AppItemVoucherCustomerGuideInfo
from alipay.aop.api.domain.AppItemVoucherDeductInfo import AppItemVoucherDeductInfo
from alipay.aop.api.domain.AppItemVoucherDisplayPatternInfo import AppItemVoucherDisplayPatternInfo
from alipay.aop.api.domain.AppItemVoucherSendModeInfo import AppItemVoucherSendModeInfo
from alipay.aop.api.domain.AppItemVoucherUseRuleInfo import AppItemVoucherUseRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingToolActivityAppitemvoucherCreateModel(AlipayModel):
    app_item_activity_base_info: Optional[AppItemActivityBaseInfo] = None
    app_item_voucher_available_scope_info: Optional[AppItemVoucherAvailableScopeInfo] = None
    app_item_voucher_budget_supply_info: Optional[AppItemVoucherBudgetSupplyInfo] = None
    app_item_voucher_customer_guide_info: Optional[AppItemVoucherCustomerGuideInfo] = None
    app_item_voucher_deduct_info: Optional[AppItemVoucherDeductInfo] = None
    app_item_voucher_display_pattern_info: Optional[AppItemVoucherDisplayPatternInfo] = None
    app_item_voucher_send_mode_info: Optional[AppItemVoucherSendModeInfo] = None
    app_item_voucher_use_rule_info: Optional[AppItemVoucherUseRuleInfo] = None
    out_biz_no: Optional[str] = None
