#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmEpAePrepayExtParam(AlipayModel):
    gmt_audit: Optional[str] = None
    pay_time: Optional[str] = None
    ship_time: Optional[str] = None
    tenant_site: Optional[str] = None
