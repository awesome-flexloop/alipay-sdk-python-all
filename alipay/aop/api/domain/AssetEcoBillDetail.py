#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetEcoOrderBillDetail import AssetEcoOrderBillDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetEcoBillDetail(AlipayModel):
    bill_entity: Optional[str] = None
    bill_no: Optional[str] = None
    eco_code: Optional[str] = None
    eco_order_bill_details: Optional[List[AssetEcoOrderBillDetail]] = None
    fee_price: Optional[str] = None
    shop_code: Optional[str] = None
