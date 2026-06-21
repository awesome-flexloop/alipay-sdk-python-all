#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosCategoryModifyModel(AlipayModel):
    cate_id: Optional[str] = None
    cate_name: Optional[str] = None
    shop_id: Optional[str] = None
