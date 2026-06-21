#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleRoyaltyInfo import RecycleRoyaltyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleRoyaltyRelationModifyModel(AlipayModel):
    merchant_order_no: Optional[str] = None
    open_id: Optional[str] = None
    royalty_info_list: Optional[List[RecycleRoyaltyInfo]] = None
    user_id: Optional[str] = None
