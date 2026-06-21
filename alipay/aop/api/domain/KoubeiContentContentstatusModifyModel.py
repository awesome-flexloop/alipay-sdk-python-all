#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiContentContentstatusModifyModel(AlipayModel):
    content_id: Optional[str] = None
    memo: Optional[str] = None
    reason: Optional[str] = None
    status: Optional[str] = None
