#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniAppSecondCategoryInfo import MiniAppSecondCategoryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppFirstCategoryInfo(AlipayModel):
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    child_category: Optional[List[MiniAppSecondCategoryInfo]] = None
