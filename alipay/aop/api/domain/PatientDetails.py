#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PatientDetails(AlipayModel):
    has_enter_room: Optional[str] = None
    patient_id: Optional[str] = None
    rtc_user_id: Optional[str] = None
    user_id: Optional[str] = None
