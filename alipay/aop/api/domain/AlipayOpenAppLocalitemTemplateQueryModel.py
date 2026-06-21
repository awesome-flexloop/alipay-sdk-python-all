#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppLocalitemTemplateQueryModel(AlipayModel):
    category_id: Optional[str] = None
    item_type: Optional[str] = None
