#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoyaltyDetail(AlipayModel):
    amount: Optional[str] = None
    detail_id: Optional[str] = None
    error_code: Optional[str] = None
    error_desc: Optional[str] = None
    execute_dt: Optional[str] = None
    operation_type: Optional[str] = None
    state: Optional[str] = None
    trans_in: Optional[str] = None
    trans_in_open_id: Optional[str] = None
    trans_in_type: Optional[str] = None
    trans_out: Optional[str] = None
    trans_out_open_id: Optional[str] = None
    trans_out_type: Optional[str] = None
