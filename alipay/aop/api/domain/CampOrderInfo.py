#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CampOrderInfo(AlipayModel):
    camp_id: Optional[str] = None
    camp_order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    status: Optional[str] = None
