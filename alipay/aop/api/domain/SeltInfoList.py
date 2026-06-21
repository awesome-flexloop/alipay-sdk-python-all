#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SeltInfoList(AlipayModel):
    advance_pay: Optional[str] = None
    claim_amount: Optional[str] = None
    claim_detail: Optional[str] = None
    claim_status_desc: Optional[str] = None
    fund_opst_ac_nbr: Optional[str] = None
    fund_opst_ac_type: Optional[str] = None
    fund_opst_org_nm: Optional[str] = None
    personal_pay: Optional[str] = None
    repay_time: Optional[str] = None
    selt_id: Optional[str] = None
    withdraw_no: Optional[str] = None
