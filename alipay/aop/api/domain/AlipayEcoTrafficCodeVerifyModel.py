#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoTrafficCodeVerifyModel(AlipayModel):
    cert_service_type: Optional[str] = None
    cert_type: Optional[str] = None
    offline_cert: Optional[str] = None
    parse_mode: Optional[str] = None
    user_id: Optional[str] = None
