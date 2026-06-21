#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DentalInquiryArchivesDiseaseInfo import DentalInquiryArchivesDiseaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DentalInquiryArchivesInfo(AlipayModel):
    diseases: Optional[List[DentalInquiryArchivesDiseaseInfo]] = None
    doctor_avatar: Optional[str] = None
    doctor_name: Optional[str] = None
    doctor_suggestion: Optional[str] = None
    doctor_title: Optional[str] = None
    health_level: Optional[str] = None
    health_score: Optional[str] = None
    inquiry_time: Optional[str] = None
    out_doctor_id: Optional[str] = None
    out_shop_id: Optional[str] = None
