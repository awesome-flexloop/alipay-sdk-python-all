#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InquiryDoctorShiftCaseData import InquiryDoctorShiftCaseData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InquiryChannel(AlipayModel):
    inquiry_doctor_shift_case_list: Optional[List[InquiryDoctorShiftCaseData]] = None
    inquiry_mode: Optional[str] = None
    inquiry_price: Optional[str] = None
    inquiry_status: Optional[str] = None
    inquiry_type: Optional[str] = None
    inquiry_url: Optional[str] = None
    register_flag: Optional[str] = None
    service_duration: Optional[str] = None
