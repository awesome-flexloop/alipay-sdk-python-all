#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpuDetailInfo(AlipayModel):
    category: Optional[str] = None
    category_id: Optional[str] = None
    description: Optional[str] = None
    id: Optional[str] = None
    image: Optional[str] = None
    name: Optional[str] = None
    sales_status: Optional[str] = None
    sales_status_desc: Optional[str] = None
    spu_id: Optional[str] = None
