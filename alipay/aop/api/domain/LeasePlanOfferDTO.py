#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LeasePlanOfferDTO(AlipayModel):
    lessor_path: Optional[str] = None
    lessor_pid: Optional[str] = None
    offer_time: Optional[str] = None
    price: Optional[str] = None
    sku_id: Optional[str] = None
    status: Optional[str] = None
