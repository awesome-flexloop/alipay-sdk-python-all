#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InpatientNursingPatientInfo(AlipayModel):
    age: Optional[str] = None
    applicant_phone: Optional[str] = None
    disease_description: Optional[str] = None
    disease_photo_url_list: Optional[str] = None
    gender: Optional[str] = None
    id_card_no: Optional[str] = None
    id_card_type: Optional[str] = None
    medical_document_url_list: Optional[str] = None
    patient_name: Optional[str] = None
    patient_relation: Optional[str] = None
    phone: Optional[str] = None
    special_requirements: Optional[str] = None
