#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTaxiOrderpriceQueryModel(AlipayModel):
    channel_type: Optional[str] = None
    order_id: Optional[str] = None
    request_time: Optional[str] = None
