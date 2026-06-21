#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMallCategoryQueryModel(AlipayModel):
    category_ids: Optional[str] = None
    parent_category_id: Optional[str] = None
