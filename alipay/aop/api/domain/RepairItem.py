#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepairItem(AlipayModel):
    part_id: Optional[str] = None
    pay_type: Optional[str] = None
    price: Optional[str] = None
    repair_degree: Optional[str] = None
    repair_type: Optional[str] = None
