#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsPayEntryDTO(AlipayModel):
    fee: Optional[str] = None
    in_account_no: Optional[str] = None
    in_account_type: Optional[str] = None
    out_account_no: Optional[str] = None
    out_account_type: Optional[str] = None
    pay_flow_id: Optional[str] = None
    pay_time: Optional[str] = None
