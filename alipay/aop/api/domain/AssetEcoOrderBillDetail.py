#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetEcoFeeDetail import AssetEcoFeeDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetEcoOrderBillDetail(AlipayModel):
    actual_fee_price: Optional[str] = None
    bill_entity: Optional[str] = None
    bill_status: Optional[str] = None
    busi_platform: Optional[str] = None
    correct_fee_price: Optional[str] = None
    eco_code: Optional[str] = None
    eco_fee_details: Optional[List[AssetEcoFeeDetail]] = None
    eco_order_id: Optional[str] = None
    order_date: Optional[str] = None
    out_order_id: Optional[str] = None
    shop_code: Optional[str] = None
    unbill_reason: Optional[str] = None
