#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PurchaseInfo import PurchaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentOfflineShoppingDTO(AlipayModel):
    purchase_infos: Optional[List[PurchaseInfo]] = None
    relate_order_id: Optional[str] = None
