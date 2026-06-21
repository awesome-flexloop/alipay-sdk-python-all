#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingToolMallPointsSyncModel(AlipayModel):
    activity_id: Optional[str] = None
    biz_type: Optional[str] = None
    gmt_end: Optional[str] = None
    json_content: Optional[str] = None
    mall_id: Optional[str] = None
    operate: Optional[str] = None
    out_biz_id: Optional[str] = None
    state: Optional[str] = None
    trade_id: Optional[str] = None
    user_id: Optional[str] = None
