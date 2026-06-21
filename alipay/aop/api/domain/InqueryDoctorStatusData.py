#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InquiryChannel import InquiryChannel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InqueryDoctorStatusData(AlipayModel):
    average_time: Optional[str] = None
    doctor_platform_status: Optional[str] = None
    evaluation_score: Optional[str] = None
    id_no: Optional[str] = None
    inquiry_channel_list: Optional[List[InquiryChannel]] = None
    merchant_doctor_id: Optional[str] = None
    num_of_people_served: Optional[str] = None
    practicing_doctor_certificate_no: Optional[str] = None
    public_time: Optional[str] = None
