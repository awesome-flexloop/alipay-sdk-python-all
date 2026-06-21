#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleDeductOutVO import RecycleDeductOutVO
from alipay.aop.api.domain.RecycleInspectProductVO import RecycleInspectProductVO
from alipay.aop.api.domain.RecycleRoyaltyInfo import RecycleRoyaltyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleOrderMerchantConfirmModel(AlipayModel):
    deduct_out: Optional[RecycleDeductOutVO] = None
    inspect_products: Optional[List[RecycleInspectProductVO]] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    order_inspect_price: Optional[str] = None
    out_order_id: Optional[str] = None
    royalty_infos: Optional[List[RecycleRoyaltyInfo]] = None
    user_id: Optional[str] = None
