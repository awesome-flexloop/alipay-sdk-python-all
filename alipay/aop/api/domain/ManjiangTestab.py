#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ManjiangTestabc import ManjiangTestabc
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ManjiangTestab(AlipayModel):
    comflex_1: Optional[str] = None
    tes: Optional[ManjiangTestabc] = None
