#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChinaMobileHead(AlipayModel):
    api_id: Optional[str] = None
    channel_code: Optional[str] = None
    china_mobile_sign: Optional[str] = None
    china_mobile_version: Optional[str] = None
    req_time: Optional[str] = None
    transaction_id: Optional[str] = None
