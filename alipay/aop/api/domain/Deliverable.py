#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Deliverable(AlipayModel):
    acceptor: Optional[str] = None
    content: Optional[str] = None
    remark: Optional[str] = None
    standard: Optional[str] = None
