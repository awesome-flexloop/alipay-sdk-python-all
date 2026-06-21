#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalAppointmentOrderUploadExtInfo(AlipayModel):
    call_num_url: Optional[str] = None
    department: Optional[str] = None
    dept_loc: Optional[str] = None
    dept_num: Optional[str] = None
    doctor: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_rank: Optional[str] = None
    hospital: Optional[str] = None
    hospital_id_type: Optional[str] = None
    hospital_register_id: Optional[str] = None
    medical_num: Optional[str] = None
    merchant_order_link_page: Optional[str] = None
    navigation: Optional[str] = None
    patient: Optional[str] = None
    scheduled_time: Optional[str] = None
    scheduled_time_period: Optional[str] = None
    take_num_url: Optional[str] = None
