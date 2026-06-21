#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAipaySubscribeStatusCheckModel(AlipayModel):
    channel: Optional[str] = None
    plan_id: Optional[str] = None
    uuid: Optional[str] = None
