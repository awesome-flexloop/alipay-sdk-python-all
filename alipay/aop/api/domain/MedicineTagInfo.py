#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicineTagInfo(AlipayModel):
    tag_text: Optional[str] = None
    tag_type: Optional[str] = None
