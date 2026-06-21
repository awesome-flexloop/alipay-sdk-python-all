#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardRejectReasonInfo(AlipayModel):
    reject_item: Optional[str] = None
    reject_reason: Optional[str] = None
