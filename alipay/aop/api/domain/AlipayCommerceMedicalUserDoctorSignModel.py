#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalUserDoctorSignModel(AlipayModel):
    doctor_id: Optional[str] = None
    open_id: Optional[str] = None
    sign_biz_id: Optional[str] = None
    sign_biz_type: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
