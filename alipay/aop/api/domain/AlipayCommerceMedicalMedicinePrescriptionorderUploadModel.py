#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiseaseInfo import DiseaseInfo
from alipay.aop.api.domain.DrugInfo import DrugInfo
from alipay.aop.api.domain.PatientInfo import PatientInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedicinePrescriptionorderUploadModel(AlipayModel):
    depart_name: Optional[str] = None
    disease_list: Optional[List[DiseaseInfo]] = None
    doctor_name: Optional[str] = None
    drug_info_list: Optional[List[DrugInfo]] = None
    expire_time: Optional[str] = None
    ext_doctor_id: Optional[str] = None
    ext_prescription_code: Optional[str] = None
    inquiry_id: Optional[str] = None
    medical_picture_list: Optional[str] = None
    note: Optional[str] = None
    patient_info: Optional[PatientInfo] = None
    pharmacist_name: Optional[str] = None
    platform_code: Optional[str] = None
    prescription_pdf: Optional[str] = None
    prescription_png: Optional[str] = None
    prescription_status: Optional[str] = None
    prescription_time: Optional[str] = None
    prescription_type: Optional[str] = None
