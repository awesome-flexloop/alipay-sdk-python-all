#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SiteInfoKt(AlipayModel):
    account: Optional[str] = None
    password: Optional[str] = None
    site_name: Optional[str] = None
    site_type: Optional[str] = None
    site_url: Optional[str] = None
