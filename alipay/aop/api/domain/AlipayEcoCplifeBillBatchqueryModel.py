#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeBillBatchqueryModel(AlipayModel):
    acct_period: Optional[str] = None
    batch_id: Optional[str] = None
    bill_status: Optional[str] = None
    community_id: Optional[str] = None
    cost_type: Optional[str] = None
    out_room_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    release_day: Optional[str] = None
