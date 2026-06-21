#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HDFDoctorInfo import HDFDoctorInfo
from alipay.aop.api.domain.HDFMedicalContent import HDFMedicalContent
from alipay.aop.api.domain.HDFPatientInfo import HDFPatientInfo
from alipay.aop.api.domain.HDFPrescription import HDFPrescription
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOuterpaperCallbackModel(AlipayModel):
    doctor_info: Optional[HDFDoctorInfo] = None
    ext_info: Optional[str] = None
    fulfillment_order_id: Optional[str] = None
    medical_content_list: Optional[List[HDFMedicalContent]] = None
    partner_order_id: Optional[str] = None
    patient_info: Optional[HDFPatientInfo] = None
    prescription_info: Optional[HDFPrescription] = None
