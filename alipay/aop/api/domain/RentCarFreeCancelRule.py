#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarFreeCancelRule(AlipayModel):
    free_date: Optional[str] = None
    free_minutes: Optional[str] = None
    free_type: Optional[str] = None
