#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppItemTemplateQueryModel(AlipayModel):
    business_model: Optional[str] = None
    category_id: Optional[str] = None
    item_type: Optional[str] = None
