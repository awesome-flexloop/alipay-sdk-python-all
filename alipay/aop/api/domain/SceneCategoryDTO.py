#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CategoryInfoDTO import CategoryInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneCategoryDTO(AlipayModel):
    category_list: Optional[List[CategoryInfoDTO]] = None
    scene_code: Optional[str] = None
    scene_name: Optional[str] = None
