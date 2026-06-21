#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubscribeRelation(AlipayModel):
    keep_state: Optional[str] = None
    show: Optional[str] = None
    subscribe_state: Optional[str] = None
    subscribe_type: Optional[str] = None
    template_id: Optional[str] = None
