#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutputExt(AlipayModel):
    accessable: Optional[str] = None
    desc: Optional[str] = None
    field: Optional[str] = None
    name: Optional[str] = None
