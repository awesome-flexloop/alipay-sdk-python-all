#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExaminationThirdCategoryInfo import ExaminationThirdCategoryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExaminationSecondCategoryInfo(AlipayModel):
    category_code: Optional[str] = None
    category_name: Optional[str] = None
    category_state: Optional[str] = None
    category_type: Optional[str] = None
    children_list: Optional[List[ExaminationThirdCategoryInfo]] = None
    id: Optional[str] = None
    is_leaf: Optional[str] = None
    level: Optional[str] = None
    parent_id: Optional[str] = None
