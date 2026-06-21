#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataInquiryinfochangeUploadModel(AlipayModel):
    doctor_id: Optional[str] = None
    doctor_name: Optional[str] = None
    ext_doctor_id: Optional[str] = None
    inquiry_id: Optional[str] = None
    platform_code: Optional[str] = None
    reason: Optional[str] = None
