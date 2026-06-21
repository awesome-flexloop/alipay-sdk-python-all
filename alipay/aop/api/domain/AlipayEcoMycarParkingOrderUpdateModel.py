#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingOrderUpdateModel(AlipayModel):
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    user_id: Optional[str] = None
