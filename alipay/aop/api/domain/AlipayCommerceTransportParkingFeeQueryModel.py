#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportParkingFeeQueryModel(AlipayModel):
    identity_id: Optional[str] = None
    identity_type: Optional[str] = None
    license_plate_no: Optional[str] = None
    request_channel: Optional[str] = None
