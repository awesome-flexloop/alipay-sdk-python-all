#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderVoucherAvailableCityCode import OrderVoucherAvailableCityCode
from alipay.aop.api.domain.OrderVoucherAvailableShop import OrderVoucherAvailableShop
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableScope(AlipayModel):
    order_voucher_available_city_code: Optional[OrderVoucherAvailableCityCode] = None
    order_voucher_available_shop: Optional[OrderVoucherAvailableShop] = None
    voucher_available_type: Optional[str] = None
