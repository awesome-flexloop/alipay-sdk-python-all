#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomsDeclareRecordInfo(AlipayModel):
    alipay_declare_no: Optional[str] = None
    amount: Optional[str] = None
    customs_place: Optional[str] = None
    customs_result_code: Optional[str] = None
    customs_result_info: Optional[str] = None
    customs_result_return_time: Optional[str] = None
    is_split: Optional[str] = None
    last_modified_time: Optional[str] = None
    memo: Optional[str] = None
    merchant_customs_code: Optional[str] = None
    merchant_customs_name: Optional[str] = None
    out_request_no: Optional[str] = None
    status: Optional[str] = None
    sub_out_biz_no: Optional[str] = None
    trade_no: Optional[str] = None
