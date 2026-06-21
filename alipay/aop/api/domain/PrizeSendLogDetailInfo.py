#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeSendLogDetailInfo(AlipayModel):
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    modulus: Optional[str] = None
    out_biz_no: Optional[str] = None
    price: Optional[str] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    prize_type: Optional[str] = None
    send_order_id: Optional[str] = None
    task_id: Optional[str] = None
    user_id: Optional[str] = None
