#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GroupPurchaseContactInfo import GroupPurchaseContactInfo
from alipay.aop.api.domain.GroupPurchaseShopInfo import GroupPurchaseShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpInteopGrouppurchaseCreateModel(AlipayModel):
    contact_info: Optional[GroupPurchaseContactInfo] = None
    inteop_order_no: Optional[str] = None
    inteop_shop_info: Optional[GroupPurchaseShopInfo] = None
