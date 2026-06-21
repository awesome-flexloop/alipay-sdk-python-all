#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DoctorMsgContent(AlipayModel):
    ext_doctor_id: Optional[str] = None
    platform_code: Optional[str] = None
    qualification_status: Optional[str] = None
    reason: Optional[str] = None
    time_stamp: Optional[str] = None
