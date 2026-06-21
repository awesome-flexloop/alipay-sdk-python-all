#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntifloodRule(AlipayModel):
    cidr_block: Optional[str] = None
    end: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    source: Optional[str] = None
    start: Optional[str] = None
