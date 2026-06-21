#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderVoucherMerchantAllShopResult import OrderVoucherMerchantAllShopResult
from alipay.aop.api.domain.OrderVoucherRealShopFailInfo import OrderVoucherRealShopFailInfo
from alipay.aop.api.domain.OrderVoucherShopFailInfo import OrderVoucherShopFailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderVoucherAvailableShopResult(AlipayModel):
    order_voucher_merchant_all_shop_result: Optional[OrderVoucherMerchantAllShopResult] = None
    real_shop_fail_infos: Optional[List[OrderVoucherRealShopFailInfo]] = None
    shop_fail_infos: Optional[List[OrderVoucherShopFailInfo]] = None
    success_real_shop_ids: Optional[str] = None
    success_shop_ids: Optional[str] = None
