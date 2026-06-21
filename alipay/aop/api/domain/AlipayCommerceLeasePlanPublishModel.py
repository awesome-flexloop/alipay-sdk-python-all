#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLeasePlanPublishModel(AlipayModel):
    brand_tag: Optional[str] = None
    end_time: Optional[str] = None
    item_id: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    start_time: Optional[str] = None
