#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecyclingProxyRequest(AlipayModel):
    proxy_cert_no: Optional[str] = None
    proxy_name: Optional[str] = None
    proxy_phone: Optional[str] = None
