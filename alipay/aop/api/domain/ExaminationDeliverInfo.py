#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExaminationDeliverInfo(AlipayModel):
    address: Optional[str] = None
    carrier_order_no: Optional[str] = None
    phone: Optional[str] = None
    user_name: Optional[str] = None
