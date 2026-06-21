#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserSportsrecordQueryModel(AlipayModel):
    open_id: Optional[str] = None
    out_biz_code: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    record_date: Optional[str] = None
    sport_types: Optional[str] = None
    user_id: Optional[str] = None
