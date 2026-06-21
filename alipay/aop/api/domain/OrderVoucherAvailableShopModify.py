#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderVoucherMerchantAllShopModify import OrderVoucherMerchantAllShopModify
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderVoucherAvailableShopModify(AlipayModel):
    order_voucher_merchant_all_shop: Optional[OrderVoucherMerchantAllShopModify] = None
    real_shop_ids: Optional[str] = None
    shop_ids: Optional[str] = None
