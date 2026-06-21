#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HDFMedicalSummary import HDFMedicalSummary
from alipay.aop.api.domain.HDFPatientAttachment import HDFPatientAttachment
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFMedicalRecordInfo(AlipayModel):
    medical_summary: Optional[HDFMedicalSummary] = None
    paper_order_id: Optional[str] = None
    patient_attachment_list: Optional[List[HDFPatientAttachment]] = None
    service_end_time: Optional[str] = None
    service_start_time: Optional[str] = None
