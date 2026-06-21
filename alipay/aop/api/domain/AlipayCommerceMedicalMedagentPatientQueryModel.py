#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedagentPatientQueryModel(AlipayModel):
    channel_id: Optional[str] = None
    doctor_id: Optional[str] = None
    open_id: Optional[str] = None
    patient_birth: Optional[str] = None
    patient_cert_no: Optional[str] = None
    patient_cert_type: Optional[str] = None
    patient_gender: Optional[str] = None
    patient_name: Optional[str] = None
    patient_role: Optional[str] = None
    user_id: Optional[str] = None
