#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StandardCategoryInfo(AlipayModel):
    category_id: Optional[str] = None
    is_leaf: Optional[str] = None
    name: Optional[str] = None
    parent_id: Optional[str] = None
    path: Optional[str] = None
    root_id: Optional[str] = None
