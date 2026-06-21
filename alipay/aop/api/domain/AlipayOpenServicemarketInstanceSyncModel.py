#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketInstanceSyncModel(AlipayModel):
    consumer_uid: Optional[str] = None
    effect_date: Optional[str] = None
    event: Optional[str] = None
    expire_date: Optional[str] = None
    fin_tech_product_code: Optional[str] = None
    gmt_modified: Optional[str] = None
    instance_id: Optional[str] = None
    instance_status: Optional[str] = None
    out_biz_no: Optional[str] = None
