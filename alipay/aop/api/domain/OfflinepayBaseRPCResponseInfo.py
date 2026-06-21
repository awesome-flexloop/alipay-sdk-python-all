#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OfflinepayErrorIndicator import OfflinepayErrorIndicator
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OfflinepayBaseRPCResponseInfo(AlipayModel):
    error_indicator: Optional[OfflinepayErrorIndicator] = None
    ext_info: Optional[str] = None
    success: Optional[str] = None
    time: Optional[str] = None
