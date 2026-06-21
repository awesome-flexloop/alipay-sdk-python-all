#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Category(AlipayModel):
    shop_cate_ids: Optional[str] = None
    shop_cate_name: Optional[str] = None
