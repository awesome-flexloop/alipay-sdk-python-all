#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PlatformPrescriptionDrugInfo import PlatformPrescriptionDrugInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataPrescriptionSyncModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_order_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    audit_pharmacist_name: Optional[str] = None
    clinic_desc: Optional[str] = None
    doctor_name: Optional[str] = None
    drug_list: Optional[List[PlatformPrescriptionDrugInfo]] = None
    group_no: Optional[str] = None
    medical_institution_name: Optional[str] = None
    merchant_doctor_id: Optional[str] = None
    merchant_user_id: Optional[str] = None
    out_audit_pharmacist_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_prescription_id: Optional[str] = None
    out_prescription_url: Optional[str] = None
    patient_age: Optional[str] = None
    patient_idcard: Optional[str] = None
    patient_name: Optional[str] = None
    patient_phone: Optional[str] = None
    patient_sex: Optional[str] = None
    platform_code: Optional[str] = None
    prescription_status: Optional[str] = None
    prescription_time: Optional[str] = None
    prescription_type: Optional[str] = None
    syndrome_type: Optional[str] = None
