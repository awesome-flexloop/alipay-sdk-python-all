#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CategoryLeafDTO import CategoryLeafDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CategoryDTO(AlipayModel):
    id: Optional[str] = None
    leaf_cates: Optional[List[CategoryLeafDTO]] = None
    name: Optional[str] = None
