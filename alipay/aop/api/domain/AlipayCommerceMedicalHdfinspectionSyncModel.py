#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfinspectionSyncModel(AlipayModel):
    biz_source: Optional[str] = None
    order_code: Optional[str] = None
    order_price: Optional[str] = None
    pay_status: Optional[str] = None
    reserve_code: Optional[str] = None
    reserve_status: Optional[str] = None
    reserve_time: Optional[str] = None
    union_order_code: Optional[str] = None
