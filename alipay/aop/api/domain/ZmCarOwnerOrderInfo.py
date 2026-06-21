#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmCarOwnerOrderInfo(AlipayModel):
    biz_order_no: Optional[str] = None
    order_status: Optional[str] = None
    service_order_cnt: Optional[str] = None
