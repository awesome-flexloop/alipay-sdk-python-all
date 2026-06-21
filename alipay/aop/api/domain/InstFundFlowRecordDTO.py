#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstFundFlowRecordDTO(AlipayModel):
    biz_context: Optional[str] = None
    biz_scene: Optional[str] = None
    credit_account_no: Optional[str] = None
    credit_account_type: Optional[str] = None
    credit_open_id: Optional[str] = None
    credit_user_id: Optional[str] = None
    debit_account_no: Optional[str] = None
    debit_account_type: Optional[str] = None
    debit_open_id: Optional[str] = None
    debit_user_id: Optional[str] = None
    gmt_execute_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_result_code: Optional[str] = None
    pay_result_desc: Optional[str] = None
    record_type: Optional[str] = None
    status: Optional[str] = None
    trans_amount: Optional[str] = None
    trans_currency: Optional[str] = None
    unique_no: Optional[str] = None
