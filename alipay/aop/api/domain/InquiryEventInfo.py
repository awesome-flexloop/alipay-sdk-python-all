#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InquiryEventInfo(AlipayModel):
    consult_summary_url: Optional[str] = None
    consult_time: Optional[str] = None
    doctor_name: Optional[str] = None
    medical_report_url: Optional[str] = None
    patient_name: Optional[str] = None
    prescription_url: Optional[str] = None
    reserve_jump_url: Optional[str] = None
    reserved_doctor_name: Optional[str] = None
    reserved_time: Optional[str] = None
