#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Consultation(AlipayModel):
    app_type: Optional[str] = None
    channel: Optional[str] = None
    doctor_id: Optional[str] = None
    fulfillable: Optional[str] = None
    fulfillment_id: Optional[str] = None
    fulfillment_status: Optional[str] = None
    item_code: Optional[str] = None
    patient_id: Optional[str] = None
    service_item_id: Optional[str] = None
    service_package_id: Optional[str] = None
    service_package_name: Optional[str] = None
