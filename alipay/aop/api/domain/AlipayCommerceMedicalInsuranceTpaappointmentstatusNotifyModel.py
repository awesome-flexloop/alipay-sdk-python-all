#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceTpaappointmentstatusNotifyModel(AlipayModel):
    appointment_no: Optional[str] = None
    appointment_status: Optional[str] = None
    appointment_status_msg: Optional[str] = None
    fail_reason: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
    visit_department: Optional[str] = None
    visit_hospital: Optional[str] = None
    visit_hospital_address: Optional[str] = None
    visit_hospital_code: Optional[str] = None
    visit_store_code: Optional[str] = None
    visit_time: Optional[str] = None
