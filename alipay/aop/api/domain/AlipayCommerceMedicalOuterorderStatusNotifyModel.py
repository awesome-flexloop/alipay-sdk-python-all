#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOuterorderStatusNotifyModel(AlipayModel):
    consult_business: Optional[str] = None
    consult_summary_url: Optional[str] = None
    consult_time: Optional[str] = None
    doctor_avatar_url: Optional[str] = None
    doctor_name: Optional[str] = None
    doctor_title: Optional[str] = None
    fulfillment_order_id: Optional[str] = None
    medical_report_url: Optional[str] = None
    order_status: Optional[str] = None
    partner_order_id: Optional[str] = None
    prescription_url: Optional[str] = None
    price: Optional[str] = None
