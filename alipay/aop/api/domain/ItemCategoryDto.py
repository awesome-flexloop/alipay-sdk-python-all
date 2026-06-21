#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemCategoryDto(AlipayModel):
    category_name: Optional[str] = None
    category_type: Optional[str] = None
    full_path_name: Optional[str] = None
    node_id: Optional[str] = None
    path: Optional[str] = None
    root_node_id: Optional[str] = None
