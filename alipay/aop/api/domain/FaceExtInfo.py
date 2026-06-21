#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FaceExtInfo(AlipayModel):
    max_age: Optional[str] = None
    min_age: Optional[str] = None
    query_type: Optional[str] = None
