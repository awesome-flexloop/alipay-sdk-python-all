#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsEnrollParticipant(AlipayModel):
    out_merchant_no: Optional[str] = None
    reason: Optional[str] = None
    type: Optional[str] = None
    value: Optional[str] = None
