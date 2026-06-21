#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SharePeerPaySecurityInfo(AlipayModel):
    app_name: Optional[str] = None
    client_ip: Optional[str] = None
    external_device_id: Optional[str] = None
    terminal_type: Optional[str] = None
