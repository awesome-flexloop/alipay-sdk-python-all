#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppBainaPrizeVerifyModel(AlipayModel):
    activity_id: Optional[str] = None
    item_id: Optional[str] = None
    item_price: Optional[str] = None
    lm_order_id: Optional[str] = None
    open_id: Optional[str] = None
    out_request_no: Optional[str] = None
    point: Optional[str] = None
    user_id: Optional[str] = None
