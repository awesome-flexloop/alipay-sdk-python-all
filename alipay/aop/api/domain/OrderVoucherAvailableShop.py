#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderVoucherMerchantAllShop import OrderVoucherMerchantAllShop
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderVoucherAvailableShop(AlipayModel):
    order_voucher_merchant_all_shop: Optional[OrderVoucherMerchantAllShop] = None
    real_shop_ids: Optional[str] = None
    shop_ids: Optional[str] = None
