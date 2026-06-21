#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlarmSubscribe(AlipayModel):
    group_id: Optional[str] = None
    id: Optional[str] = None
    subscribe_types: Optional[str] = None
    subscriber: Optional[str] = None
