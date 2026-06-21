#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemCreateExtInfo(AlipayModel):
    action_link: Optional[str] = None
    biz_from: Optional[str] = None
    ext_desc: Optional[str] = None
    shop_id: Optional[str] = None
