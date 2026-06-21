#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderVoucherAvailableShopResult import OrderVoucherAvailableShopResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderVoucherAvailableScopeResult(AlipayModel):
    order_voucher_available_shop_result: Optional[OrderVoucherAvailableShopResult] = None
    voucher_available_type: Optional[str] = None
