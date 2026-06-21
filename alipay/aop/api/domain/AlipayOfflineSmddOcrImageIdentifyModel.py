#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineSmddOcrImageIdentifyModel(AlipayModel):
    afts_url: Optional[str] = None
    ocr_type: Optional[str] = None
