#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CategoryVO(AlipayModel):
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    description: Optional[str] = None
    enable: Optional[str] = None
    level: Optional[str] = None
    parent_id: Optional[str] = None
    root_id: Optional[str] = None
