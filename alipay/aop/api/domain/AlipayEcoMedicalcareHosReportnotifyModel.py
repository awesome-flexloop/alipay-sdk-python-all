#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalHospitalDeptInfo import MedicalHospitalDeptInfo
from alipay.aop.api.domain.MedicalHospitalDoctorInfo import MedicalHospitalDoctorInfo
from alipay.aop.api.domain.MedicalHospitalInfo import MedicalHospitalInfo
from alipay.aop.api.domain.MedicalHospitalReportList import MedicalHospitalReportList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMedicalcareHosReportnotifyModel(AlipayModel):
    dept_info: Optional[MedicalHospitalDeptInfo] = None
    doctor_info: Optional[MedicalHospitalDoctorInfo] = None
    extend_params: Optional[str] = None
    hos_info: Optional[MedicalHospitalInfo] = None
    notify_time: Optional[str] = None
    operate: Optional[str] = None
    patient_card_no: Optional[str] = None
    patient_card_type: Optional[str] = None
    patient_name: Optional[str] = None
    reg_out_trade_no: Optional[str] = None
    report_list: Optional[List[MedicalHospitalReportList]] = None
    third_no: Optional[str] = None
    treat_out_trade_no: Optional[str] = None
    user_id: Optional[str] = None
