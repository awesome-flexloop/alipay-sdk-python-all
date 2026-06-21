#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiCvOcrVatinvoiceIdentifyModel(AlipayModel):
    file_type: Optional[str] = None
    image_raw: Optional[str] = None
    image_url: Optional[str] = None
    source: Optional[str] = None
    trace_id: Optional[str] = None
