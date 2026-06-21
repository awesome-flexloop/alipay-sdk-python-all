#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticsOrderModifyDTO(AlipayModel):
    delivery_id: Optional[str] = None
    original_delivery_id: Optional[str] = None
    original_waybill_id: Optional[str] = None
    waybill_id: Optional[str] = None
