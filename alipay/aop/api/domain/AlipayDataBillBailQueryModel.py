#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataBillBailQueryModel(AlipayModel):
    bail_type: Optional[str] = None
    biz_orig_no: Optional[str] = None
    end_time: Optional[str] = None
    start_time: Optional[str] = None
    trans_log_id: Optional[str] = None
