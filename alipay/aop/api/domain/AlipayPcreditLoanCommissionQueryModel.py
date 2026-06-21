#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanCommissionQueryModel(AlipayModel):
    account_id: Optional[str] = None
    account_type: Optional[str] = None
    biz_date: Optional[str] = None
    channel: Optional[str] = None
    enterprise_id: Optional[str] = None
    out_request_no: Optional[str] = None
    store_id: Optional[str] = None
