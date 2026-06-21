#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceTechnicianDeleteModel(AlipayModel):
    out_technician_id: Optional[str] = None
    shop_id: Optional[str] = None
    technician_id: Optional[str] = None
