#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseProcessInstanceAddmemoModel(AlipayModel):
    memo: Optional[str] = None
    operator_id: Optional[str] = None
    puid: Optional[str] = None
