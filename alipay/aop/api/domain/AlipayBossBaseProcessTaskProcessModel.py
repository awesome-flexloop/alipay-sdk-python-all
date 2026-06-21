#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseProcessTaskProcessModel(AlipayModel):
    context: Optional[str] = None
    idempotent_id: Optional[str] = None
    memo: Optional[str] = None
    node: Optional[str] = None
    operate: Optional[str] = None
    operator: Optional[str] = None
    priority: Optional[str] = None
    puid: Optional[str] = None
    sub_contexts: Optional[str] = None
