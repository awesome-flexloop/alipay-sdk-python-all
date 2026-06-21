#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportParkingAssistantQueryModel(AlipayModel):
    license_plate_color: Optional[str] = None
    license_plate_no: Optional[str] = None
