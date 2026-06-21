#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChannelBizData(AlipayModel):
    goods_info: Optional[str] = None
    order_info: Optional[str] = None
    order_no: Optional[str] = None
    premium_factor: Optional[str] = None
