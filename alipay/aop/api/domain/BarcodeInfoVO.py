#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BarcodeInfoVO(AlipayModel):
    barcode: Optional[str] = None
    barcode_type: Optional[str] = None
