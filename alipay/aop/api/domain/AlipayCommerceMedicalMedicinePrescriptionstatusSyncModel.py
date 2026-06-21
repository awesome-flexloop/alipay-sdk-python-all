#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedicinePrescriptionstatusSyncModel(AlipayModel):
    checker_hand_signature_url: Optional[str] = None
    checker_name: Optional[str] = None
    ext_prescription_code: Optional[str] = None
    inquiry_id: Optional[str] = None
    platform_code: Optional[str] = None
    prescription_status: Optional[str] = None
    reason: Optional[str] = None
