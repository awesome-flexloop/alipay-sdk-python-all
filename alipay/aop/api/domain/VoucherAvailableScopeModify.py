#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderVoucherAvailableCityCodeModify import OrderVoucherAvailableCityCodeModify
from alipay.aop.api.domain.OrderVoucherAvailableShopModify import OrderVoucherAvailableShopModify
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableScopeModify(AlipayModel):
    modify_type: Optional[str] = None
    order_voucher_available_city_code: Optional[OrderVoucherAvailableCityCodeModify] = None
    order_voucher_available_shop: Optional[OrderVoucherAvailableShopModify] = None
