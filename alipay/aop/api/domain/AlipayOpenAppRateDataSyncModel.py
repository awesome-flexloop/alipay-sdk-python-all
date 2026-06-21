#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppRateDataSyncModel(AlipayModel):
    biz_no: Optional[str] = None
    control_status: Optional[str] = None
    in_biz_account: Optional[str] = None
    oper_type: Optional[str] = None
    out_biz_account: Optional[str] = None
    rate_id: Optional[str] = None
    score: Optional[str] = None
    shop_id: Optional[str] = None
    source: Optional[str] = None
    type: Optional[str] = None
