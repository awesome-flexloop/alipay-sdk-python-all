#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderVoucherShopFailInfo import OrderVoucherShopFailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderVoucherMerchantAllShopResult(AlipayModel):
    exclude_shop_fail_infos: Optional[List[OrderVoucherShopFailInfo]] = None
    success_exclude_shop_ids: Optional[str] = None
