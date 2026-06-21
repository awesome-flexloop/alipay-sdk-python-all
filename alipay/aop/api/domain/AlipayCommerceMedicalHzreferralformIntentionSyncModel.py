#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHzreferralformIntentionSyncModel(AlipayModel):
    doctor_remark: Optional[str] = None
    process_time: Optional[str] = None
    referral_form_id: Optional[str] = None
    status: Optional[str] = None
    visit_department: Optional[str] = None
    visit_doctor: Optional[str] = None
    visit_hospital: Optional[str] = None
    visit_time: Optional[str] = None
