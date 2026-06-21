#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NewsNerEntity(AlipayModel):
    entity: Optional[str] = None
    entity_type: Optional[str] = None
    weight: Optional[str] = None
