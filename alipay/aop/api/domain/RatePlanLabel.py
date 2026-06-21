#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RatePlanLabel(AlipayModel):
    label_category: Optional[str] = None
    label_desc: Optional[str] = None
    label_id: Optional[str] = None
    label_name: Optional[str] = None
