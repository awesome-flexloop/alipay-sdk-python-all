#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberEnterInfo(AlipayModel):
    doctor_has_entered: Optional[str] = None
    doctor_is_present: Optional[str] = None
    patient_is_present: Optional[str] = None
    video_conference_id: Optional[str] = None
