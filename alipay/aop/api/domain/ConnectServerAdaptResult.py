#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConnectServerAdaptResult(AlipayModel):
    count: Optional[str] = None
    is_service_time: Optional[str] = None
    portal_msg: Optional[str] = None
    visitor_id: Optional[str] = None
    visitor_token: Optional[str] = None
    visitor_type: Optional[str] = None
    welcome: Optional[str] = None
