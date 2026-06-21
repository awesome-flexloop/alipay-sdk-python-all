#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTaxiDriverstatusQueryModel(AlipayModel):
    request_time: Optional[str] = None
    sys_driver_id: Optional[str] = None
