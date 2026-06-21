#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Advisory(AlipayModel):
    doctor_id: Optional[str] = None
    fulfillment_id: Optional[str] = None
    fulfillment_status: Optional[str] = None
    item_code: Optional[str] = None
    open_id: Optional[str] = None
    patient_disease: Optional[str] = None
    patient_gender: Optional[str] = None
    patient_id: Optional[str] = None
    patient_name: Optional[str] = None
    patient_phone: Optional[str] = None
    service_package_id: Optional[str] = None
    service_package_name: Optional[str] = None
    user_id: Optional[str] = None
