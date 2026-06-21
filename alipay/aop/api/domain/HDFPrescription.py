#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HDFDrugInfo import HDFDrugInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFPrescription(AlipayModel):
    check_time: Optional[str] = None
    create_doctor_id: Optional[str] = None
    create_doctor_name: Optional[str] = None
    create_time: Optional[str] = None
    diagnosis: Optional[str] = None
    drug_info: Optional[List[HDFDrugInfo]] = None
    expire_time: Optional[str] = None
    faculty_name: Optional[str] = None
    partner_prescription_id: Optional[str] = None
    patient_age: Optional[str] = None
    patient_name: Optional[str] = None
    patient_sex: Optional[str] = None
    pharmacist_id: Optional[str] = None
    pharmacist_name: Optional[str] = None
    prescription_id: Optional[str] = None
    prescription_note: Optional[str] = None
    weight: Optional[str] = None
