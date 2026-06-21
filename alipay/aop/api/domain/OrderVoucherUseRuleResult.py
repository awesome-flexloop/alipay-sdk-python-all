#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderVoucherAvailableScopeResult import OrderVoucherAvailableScopeResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderVoucherUseRuleResult(AlipayModel):
    voucher_available_scope_result: Optional[OrderVoucherAvailableScopeResult] = None
