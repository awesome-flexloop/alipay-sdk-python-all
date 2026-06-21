#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QualityDetectDetail(AlipayModel):
    burning_time_stamp: Optional[str] = None
    detect_detail: Optional[str] = None
    dynamic_nfc_url: Optional[str] = None
    nfc_url: Optional[str] = None
    quality_time_stamp: Optional[str] = None
    unique_id: Optional[str] = None
