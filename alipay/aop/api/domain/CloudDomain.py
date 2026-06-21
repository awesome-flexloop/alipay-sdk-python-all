#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudDomain(AlipayModel):
    cname: Optional[str] = None
    connect_status: Optional[str] = None
    force_https: Optional[str] = None
    has_cert: Optional[str] = None
    is_custom: Optional[str] = None
    name: Optional[str] = None
    ssl_cert: Optional[str] = None
    ssl_key: Optional[str] = None
