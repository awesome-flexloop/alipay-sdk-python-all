#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetEcoIotOrderInfo(AlipayModel):
    apply_date: Optional[str] = None
    apply_order_id: Optional[str] = None
    first_bind_date: Optional[str] = None
    is_active: Optional[str] = None
    is_rebate_eligible: Optional[str] = None
    out_biz_no: Optional[str] = None
    sn: Optional[str] = None
