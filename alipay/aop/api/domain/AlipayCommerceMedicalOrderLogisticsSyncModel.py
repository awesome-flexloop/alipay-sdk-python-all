#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOrderLogisticsSyncModel(AlipayModel):
    carrier_order_no: Optional[str] = None
    courier_name: Optional[str] = None
    courier_phone: Optional[str] = None
    latitude: Optional[str] = None
    logistics_status: Optional[str] = None
    longitude: Optional[str] = None
    order_no: Optional[str] = None
    provider_code: Optional[str] = None
    provider_phone: Optional[str] = None
    reason: Optional[str] = None
    reason_code: Optional[str] = None
    utc: Optional[str] = None
