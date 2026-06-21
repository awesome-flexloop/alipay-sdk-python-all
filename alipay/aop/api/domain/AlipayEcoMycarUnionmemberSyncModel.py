#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarUnionmemberSyncModel(AlipayModel):
    biz_card_no: Optional[str] = None
    brand_id: Optional[str] = None
    card_template_id: Optional[str] = None
    level: Optional[str] = None
    manufacturer_id: Optional[str] = None
    model_id: Optional[str] = None
    occur_time: Optional[str] = None
    open_date: Optional[str] = None
    open_id: Optional[str] = None
    opt: Optional[str] = None
    series_id: Optional[str] = None
    user_id: Optional[str] = None
    valid_date: Optional[str] = None
