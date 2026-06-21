#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PayerAccountDTO import PayerAccountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundPlanDTO(AlipayModel):
    account_id: Optional[str] = None
    amount: Optional[str] = None
    calendar_type: Optional[str] = None
    creator_id: Optional[str] = None
    creator_open_id: Optional[str] = None
    date: Optional[str] = None
    end_date: Optional[str] = None
    fund_plan_id: Optional[str] = None
    incremental_amount: Optional[str] = None
    initial_amount: Optional[str] = None
    next_execution: Optional[str] = None
    out_biz_no: Optional[str] = None
    payer_account: Optional[PayerAccountDTO] = None
    plan_mode: Optional[str] = None
    plan_times: Optional[str] = None
    remark: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
