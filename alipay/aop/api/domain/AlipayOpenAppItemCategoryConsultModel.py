#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppItemCategoryConsultModel(AlipayModel):
    img_id: Optional[str] = None
    item_type: Optional[str] = None
    path: Optional[str] = None
    title: Optional[str] = None
