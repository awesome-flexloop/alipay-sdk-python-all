#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BatchFinishInfo(AlipayModel):
    batch_amount: Optional[str] = None
    batch_currency: Optional[str] = None
    batch_id: Optional[str] = None
    batch_num: Optional[str] = None
    batch_status: Optional[str] = None
    batch_type: Optional[str] = None
    dimension: Optional[str] = None
    gmt_success: Optional[str] = None
    out_request_no: Optional[str] = None
