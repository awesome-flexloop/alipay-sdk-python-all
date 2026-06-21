#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHzreferralformMessagedetailGetModel(AlipayModel):
    query: Optional[str] = None
    referral_from_id: Optional[str] = None
