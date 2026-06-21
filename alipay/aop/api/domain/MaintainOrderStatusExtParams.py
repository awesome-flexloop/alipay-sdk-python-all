#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MaintainOrderStatusExtParams(AlipayModel):
    logistics_code: Optional[str] = None
    logistics_company: Optional[str] = None
    logistics_no: Optional[str] = None
    order_status_txt: Optional[str] = None
    receiver_addr: Optional[str] = None
    sender_addr: Optional[str] = None
