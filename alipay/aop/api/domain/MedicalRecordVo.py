#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalRecordVo(AlipayModel):
    avatar: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_name: Optional[str] = None
    hospital_name: Optional[str] = None
    medical_content: Optional[str] = None
    medical_record_id: Optional[str] = None
    medical_title: Optional[str] = None
    third_class: Optional[str] = None
    title: Optional[str] = None
