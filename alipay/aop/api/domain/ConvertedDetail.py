#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConvertedDetail(AlipayModel):
    converted_id: Optional[str] = None
    converted_name: Optional[str] = None
