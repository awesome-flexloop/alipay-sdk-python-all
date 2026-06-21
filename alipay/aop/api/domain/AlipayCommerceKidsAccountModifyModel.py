#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceKidsAccountModifyModel(AlipayModel):
    birthday: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    out_biz_id: Optional[str] = None
    out_biz_type: Optional[str] = None
    scene_code: Optional[str] = None
