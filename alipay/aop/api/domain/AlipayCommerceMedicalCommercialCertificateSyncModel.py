#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalCommercialCertificateSyncModel(AlipayModel):
    business_date: Optional[str] = None
    open_id: Optional[str] = None
    out_no: Optional[str] = None
    target: Optional[str] = None
    user_id: Optional[str] = None
    user_mobile: Optional[str] = None
