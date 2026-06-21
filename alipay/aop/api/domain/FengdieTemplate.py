#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieTemplate(AlipayModel):
    id: Optional[str] = None
    maintainer: Optional[str] = None
    name: Optional[str] = None
    snapshot: Optional[str] = None
    summary: Optional[str] = None
    title: Optional[str] = None
