#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderSnstradeQueryModel(AlipayModel):
    asset_access_id: Optional[str] = None
    biz_date: Optional[str] = None
    ch_info: Optional[str] = None
