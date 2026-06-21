#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EntertainmentOrderInfo import EntertainmentOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEntertainmentOrderUploadModel(AlipayModel):
    entertainment_order_info: Optional[EntertainmentOrderInfo] = None
