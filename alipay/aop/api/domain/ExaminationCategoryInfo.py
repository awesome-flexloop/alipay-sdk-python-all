#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExaminationSecondCategoryInfo import ExaminationSecondCategoryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExaminationCategoryInfo(AlipayModel):
    category_code: Optional[str] = None
    category_name: Optional[str] = None
    category_state: Optional[str] = None
    category_type: Optional[str] = None
    children_list: Optional[List[ExaminationSecondCategoryInfo]] = None
    id: Optional[str] = None
    is_leaf: Optional[str] = None
    level: Optional[str] = None
    parent_id: Optional[str] = None
