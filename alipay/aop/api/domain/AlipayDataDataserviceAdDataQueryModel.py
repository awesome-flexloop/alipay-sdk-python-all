#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdDataQueryModel(AlipayModel):
    ad_level: Optional[str] = None
    biz_token: Optional[str] = None
    charge_type: Optional[str] = None
    end_date: Optional[str] = None
    outer_id_list: Optional[str] = None
    query_type: Optional[str] = None
    start_date: Optional[str] = None
