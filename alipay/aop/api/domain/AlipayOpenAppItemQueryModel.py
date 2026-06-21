#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppItemQueryModel(AlipayModel):
    item_id: Optional[str] = None
    need_edit_spu: Optional[str] = None
    out_item_id: Optional[str] = None
