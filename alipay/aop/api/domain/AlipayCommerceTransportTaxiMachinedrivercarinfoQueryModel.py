#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTaxiMachinedrivercarinfoQueryModel(AlipayModel):
    driver_open_id: Optional[str] = None
    driver_user_id: Optional[str] = None
    request_id: Optional[str] = None
    request_time: Optional[str] = None
