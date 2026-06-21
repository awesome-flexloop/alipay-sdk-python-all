#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CashVoucherValueInfo import CashVoucherValueInfo
from alipay.aop.api.domain.ExchangeVoucherValueInfo import ExchangeVoucherValueInfo
from alipay.aop.api.domain.VoucherPrincipalInfo import VoucherPrincipalInfo
from alipay.aop.api.domain.VoucherRuleInfo import VoucherRuleInfo
from alipay.aop.api.domain.VoucherUsageInfo import VoucherUsageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserKabaoVoucherCreateModel(AlipayModel):
    batch_id: Optional[str] = None
    biz_use_scene: Optional[str] = None
    cash_voucher_value_info: Optional[CashVoucherValueInfo] = None
    end_date: Optional[str] = None
    exchange_voucher_value_info: Optional[ExchangeVoucherValueInfo] = None
    open_id: Optional[str] = None
    out_instance_id: Optional[str] = None
    principal_info: Optional[VoucherPrincipalInfo] = None
    rule_info: Optional[VoucherRuleInfo] = None
    start_date: Optional[str] = None
    type: Optional[str] = None
    usage_info: Optional[VoucherUsageInfo] = None
    user_id: Optional[str] = None
