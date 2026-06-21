#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OcrData(AlipayModel):
    ocr_data_key: Optional[str] = None
    ocr_data_value: Optional[str] = None
