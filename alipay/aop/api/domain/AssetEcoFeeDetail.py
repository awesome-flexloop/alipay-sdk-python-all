#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetEcoFeeDetail(AlipayModel):
    bill_entity: Optional[str] = None
    fee_price: Optional[str] = None
    fee_time: Optional[str] = None
    fee_type: Optional[str] = None
    unbill_reason: Optional[str] = None
