#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExaminationThirdCategoryInfo(AlipayModel):
    category_code: Optional[str] = None
    category_name: Optional[str] = None
    category_state: Optional[str] = None
    category_type: Optional[str] = None
    id: Optional[str] = None
    is_leaf: Optional[str] = None
    level: Optional[str] = None
    parent_id: Optional[str] = None
