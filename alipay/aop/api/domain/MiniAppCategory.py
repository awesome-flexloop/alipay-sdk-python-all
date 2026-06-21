#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppCategory(AlipayModel):
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    has_child: Optional[str] = None
    need_license: Optional[str] = None
    need_out_door_pic: Optional[str] = None
    need_special_license: Optional[str] = None
    parent_category_id: Optional[str] = None
