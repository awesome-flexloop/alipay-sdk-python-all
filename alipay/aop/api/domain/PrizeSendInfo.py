#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PrizeCustomDisplayInfo import PrizeCustomDisplayInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeSendInfo(AlipayModel):
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    modulus: Optional[str] = None
    open_id: Optional[str] = None
    price: Optional[str] = None
    prize_custom_display_info: Optional[PrizeCustomDisplayInfo] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    prize_type: Optional[str] = None
    send_order_id: Optional[str] = None
    user_id: Optional[str] = None
