#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSearchboxCategorySyncModel(AlipayModel):
    box_biz_type: Optional[str] = None
    category_id: Optional[str] = None
    category_logo: Optional[str] = None
    category_name: Optional[str] = None
    category_order: Optional[str] = None
    category_title: Optional[str] = None
