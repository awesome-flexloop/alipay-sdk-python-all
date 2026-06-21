#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppRoomrentDirectModifyModel(AlipayModel):
    item_id: Optional[str] = None
    opt_type: Optional[str] = None
    out_item_id: Optional[str] = None
    stock_num: Optional[str] = None
