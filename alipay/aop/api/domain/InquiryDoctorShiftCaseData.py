#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InquiryDoctorShiftCaseData(AlipayModel):
    ext_shift_case_id: Optional[str] = None
    register_num: Optional[str] = None
    register_status: Optional[str] = None
    shift_date: Optional[str] = None
    shift_time_slot: Optional[str] = None
    shift_time_slot_type: Optional[str] = None
