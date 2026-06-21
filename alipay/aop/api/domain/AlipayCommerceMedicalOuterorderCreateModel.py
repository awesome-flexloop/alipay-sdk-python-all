#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HDFMedicalRecordInfo import HDFMedicalRecordInfo
from alipay.aop.api.domain.HDFPatientInfo import HDFPatientInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOuterorderCreateModel(AlipayModel):
    biz_identity: Optional[str] = None
    consult_business: Optional[str] = None
    fulfillment_order_id: Optional[str] = None
    hdf_user: Optional[str] = None
    medical_record_info_list: Optional[List[HDFMedicalRecordInfo]] = None
    partner_user: Optional[str] = None
    patient_info: Optional[HDFPatientInfo] = None
    transer_info: Optional[str] = None
