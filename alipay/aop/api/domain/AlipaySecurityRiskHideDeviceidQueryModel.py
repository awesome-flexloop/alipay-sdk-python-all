#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskHideDeviceidQueryModel(AlipayModel):
    app_key_client: Optional[str] = None
    app_key_server: Optional[str] = None
    app_name: Optional[str] = None
    deviceid_token: Optional[str] = None
