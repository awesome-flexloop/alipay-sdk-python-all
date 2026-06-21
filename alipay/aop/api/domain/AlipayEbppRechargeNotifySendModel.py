#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppRechargeNotifySendModel(AlipayModel):
    face_price: Optional[str] = None
    gmt_charge: Optional[str] = None
    mobile: Optional[str] = None
    notify_type: Optional[str] = None
    open_id: Optional[str] = None
    out_user_id: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
