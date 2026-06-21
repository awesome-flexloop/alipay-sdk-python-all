#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTaxiTranscapQueryModel(AlipayModel):
    car_no: Optional[str] = None
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    request_id: Optional[str] = None
    request_time: Optional[str] = None
    vehicle_id: Optional[str] = None
