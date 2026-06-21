#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InqueryDoctorData(AlipayModel):
    auth_status: Optional[str] = None
    avator: Optional[str] = None
    change_type: Optional[str] = None
    department_name: Optional[str] = None
    doctor_desc: Optional[str] = None
    doctor_name: Optional[str] = None
    educate_grade: Optional[str] = None
    ext_depart_id: Optional[str] = None
    ext_disease_id_list: Optional[str] = None
    ext_doctor_id: Optional[str] = None
    ext_hospital_id: Optional[str] = None
    gender: Optional[str] = None
    hospital_name: Optional[str] = None
    id_no: Optional[str] = None
    practice_year: Optional[str] = None
    practicing_doctor_certificate_no: Optional[str] = None
    skilled_desc: Optional[str] = None
    skilled_disease: Optional[str] = None
    special_tags: Optional[str] = None
    title: Optional[str] = None
