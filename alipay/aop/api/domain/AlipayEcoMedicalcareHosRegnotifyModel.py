#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalHospitalDeptInfo import MedicalHospitalDeptInfo
from alipay.aop.api.domain.MedicalHospitalDoctorInfo import MedicalHospitalDoctorInfo
from alipay.aop.api.domain.MedicalHospitalInfo import MedicalHospitalInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMedicalcareHosRegnotifyModel(AlipayModel):
    biz_type: Optional[str] = None
    cancel_desc: Optional[str] = None
    cancel_reason: Optional[str] = None
    dept_info: Optional[MedicalHospitalDeptInfo] = None
    doctor_info: Optional[MedicalHospitalDoctorInfo] = None
    extend_params: Optional[str] = None
    hos_info: Optional[MedicalHospitalInfo] = None
    line_no: Optional[str] = None
    notify_time: Optional[str] = None
    operate: Optional[str] = None
    order_link: Optional[str] = None
    patient_card_no: Optional[str] = None
    patient_card_type: Optional[str] = None
    patient_name: Optional[str] = None
    reg_link: Optional[str] = None
    third_no: Optional[str] = None
    treat_date: Optional[str] = None
    treat_date_ext: Optional[str] = None
    user_id: Optional[str] = None
