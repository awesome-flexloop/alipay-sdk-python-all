#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniItemInfo(AlipayModel):
    head_img_url: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_type: Optional[str] = None
    item_type_desc: Optional[str] = None
    out_item_id: Optional[str] = None
