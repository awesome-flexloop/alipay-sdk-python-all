#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataSigningresultSyncModel(AlipayModel):
    hospital_code: Optional[str] = None
    id: Optional[str] = None
    rejection_reason: Optional[str] = None
    seller_id: Optional[str] = None
    status: Optional[str] = None
    store_id: Optional[str] = None
