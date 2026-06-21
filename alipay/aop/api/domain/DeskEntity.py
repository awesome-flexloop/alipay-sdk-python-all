#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeskEntity(AlipayModel):
    area_id: Optional[str] = None
    desk_name: Optional[str] = None
    desk_no: Optional[str] = None
    id: Optional[str] = None
    max_num: Optional[str] = None
    qr_code_id: Optional[str] = None
    relation_id: Optional[str] = None
    shop_id: Optional[str] = None
    sort_num: Optional[str] = None
