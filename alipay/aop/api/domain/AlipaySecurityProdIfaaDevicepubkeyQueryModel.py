#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdIfaaDevicepubkeyQueryModel(AlipayModel):
    ecdh_publickey: Optional[str] = None
    max_id: Optional[str] = None
    security_device_id: Optional[str] = None
    security_schema: Optional[str] = None
