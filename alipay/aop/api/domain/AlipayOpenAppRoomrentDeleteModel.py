#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppRoomrentDeleteModel(AlipayModel):
    item_id_list: Optional[str] = None
    out_item_id_list: Optional[str] = None
