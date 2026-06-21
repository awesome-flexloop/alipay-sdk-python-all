#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BedDetail(AlipayModel):
    bed_length: Optional[str] = None
    bed_number: Optional[str] = None
    bed_type: Optional[str] = None
    bed_width: Optional[str] = None
