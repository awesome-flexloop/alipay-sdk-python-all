#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EntityPagination(AlipayModel):
    current: Optional[str] = None
    page_size: Optional[str] = None
    total: Optional[str] = None
