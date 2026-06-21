#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReferralFormPageVO(AlipayModel):
    age: Optional[str] = None
    area: Optional[str] = None
    doctor_cert_no: Optional[str] = None
    gmt_create: Optional[str] = None
    real_name: Optional[str] = None
    referral_form_id: Optional[str] = None
    sex: Optional[str] = None
    status: Optional[str] = None
    user_description: Optional[str] = None
