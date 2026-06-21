#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CedsipeihuanCcomplex(AlipayModel):
    d: Optional[str] = None
    dede: Optional[str] = None
    fgrf: Optional[str] = None
    hdj_open_id: Optional[str] = None
    sdcd: Optional[str] = None
