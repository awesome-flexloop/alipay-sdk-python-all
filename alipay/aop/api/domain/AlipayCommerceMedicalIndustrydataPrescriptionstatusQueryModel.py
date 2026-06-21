#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataPrescriptionstatusQueryModel(AlipayModel):
    ext_prescription_code: Optional[str] = None
    inquiry_id: Optional[str] = None
    platform_code: Optional[str] = None
