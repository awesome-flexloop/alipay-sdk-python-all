#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLiveAdvanceDeleteModel(AlipayModel):
    alipay_advance_id: Optional[str] = None
    alipay_public_id: Optional[str] = None
    reason: Optional[str] = None
