#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemSpuVO(AlipayModel):
    category_id: Optional[str] = None
    head_img: Optional[str] = None
    item_id: Optional[str] = None
    out_item_id: Optional[str] = None
    path: Optional[str] = None
    spu_status: Optional[str] = None
    stock_num: Optional[str] = None
    title: Optional[str] = None
