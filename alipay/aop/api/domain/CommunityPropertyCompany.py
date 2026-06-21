#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommunityPropertyCompany(AlipayModel):
    description: Optional[str] = None
    logo: Optional[str] = None
    memo: Optional[str] = None
    name: Optional[str] = None
    pid: Optional[str] = None
    scale: Optional[str] = None
    short_name: Optional[str] = None
