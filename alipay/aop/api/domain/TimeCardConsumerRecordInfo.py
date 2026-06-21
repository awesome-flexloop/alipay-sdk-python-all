#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimeCardConsumerRecordInfo(AlipayModel):
    amount: Optional[str] = None
    card_id: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    log_id: Optional[str] = None
    log_type: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
