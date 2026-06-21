#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PublishConsultInfo(AlipayModel):
    amount: Optional[str] = None
    entity_id: Optional[str] = None
