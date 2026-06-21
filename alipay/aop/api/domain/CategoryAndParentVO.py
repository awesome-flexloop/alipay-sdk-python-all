#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppxCategoryVO import AppxCategoryVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CategoryAndParentVO(AlipayModel):
    cat_and_parent: Optional[List[AppxCategoryVO]] = None
