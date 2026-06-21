#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsObject(AlipayModel):
    insured_object_id: Optional[str] = None
    insured_object_info: Optional[str] = None
    type: Optional[str] = None
