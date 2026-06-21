#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PriNestOther import PriNestOther
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityJhjtestaaTestQueryModel(AlipayModel):
    ap_id: Optional[str] = None
    ap_open_id: Optional[str] = None
    complex_pri: Optional[PriNestOther] = None
