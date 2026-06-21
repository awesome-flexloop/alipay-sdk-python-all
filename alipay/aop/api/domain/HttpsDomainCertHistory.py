#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HttpsDomainCertHistory(AlipayModel):
    acme_log: Optional[str] = None
    cert: Optional[str] = None
    fullchain_cert: Optional[str] = None
    key: Optional[str] = None
    status: Optional[str] = None
    update_time: Optional[str] = None
