#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QcDialog import QcDialog
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OfflineTextQc(AlipayModel):
    caller_phone: Optional[str] = None
    channel: Optional[str] = None
    content: Optional[List[QcDialog]] = None
    incoming_time: Optional[str] = None
    rounds: Optional[str] = None
