#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ServiceFeeExtInfo import ServiceFeeExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceFeeInfo(AlipayModel):
    amount: Optional[str] = None
    bill_no: Optional[str] = None
    bill_type: Optional[str] = None
    execute_dt: Optional[str] = None
    ext_info: Optional[ServiceFeeExtInfo] = None
    pay_no: Optional[str] = None
    related_bill_no: Optional[str] = None
    trans_in_open_id: Optional[str] = None
    trans_in_user_id: Optional[str] = None
    trans_in_user_name: Optional[str] = None
    trans_out_open_id: Optional[str] = None
    trans_out_user_id: Optional[str] = None
    trans_out_user_name: Optional[str] = None
