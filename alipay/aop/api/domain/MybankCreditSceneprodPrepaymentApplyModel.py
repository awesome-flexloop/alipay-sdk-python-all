#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodPrepaymentApplyModel(AlipayModel):
    app_seq_no: Optional[str] = None
    biz_type: Optional[str] = None
    cust_name: Optional[str] = None
    drawdown_no: Optional[str] = None
    id_card_no: Optional[str] = None
    operate_mode: Optional[str] = None
    prepayment_amt: Optional[str] = None
    prepayment_apply_no: Optional[str] = None
    prepayment_int_amt: Optional[str] = None
    prepayment_pen_amt: Optional[str] = None
    prepayment_prin_amt: Optional[str] = None
    repay_mode: Optional[str] = None
    request_id: Optional[str] = None
