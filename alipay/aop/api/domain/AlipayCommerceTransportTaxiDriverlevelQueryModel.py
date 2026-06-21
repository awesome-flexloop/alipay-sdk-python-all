#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTaxiDriverlevelQueryModel(AlipayModel):
    channel: Optional[str] = None
    driver_name: Optional[str] = None
    driver_phone: Optional[str] = None
    ext_info: Optional[str] = None
