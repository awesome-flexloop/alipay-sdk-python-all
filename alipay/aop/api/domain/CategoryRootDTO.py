#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CategoryDTO import CategoryDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CategoryRootDTO(AlipayModel):
    children: Optional[List[CategoryDTO]] = None
    id: Optional[str] = None
    name: Optional[str] = None
