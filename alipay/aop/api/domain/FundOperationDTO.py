#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundOperationDTO(AlipayModel):
    agreement_no: Optional[str] = None
    amount: Optional[str] = None
    close_code: Optional[str] = None
    close_reason: Optional[str] = None
    gmt_pay: Optional[str] = None
    operation_id: Optional[str] = None
    operation_status: Optional[str] = None
    operation_type: Optional[str] = None
    order_title: Optional[str] = None
    out_request_no: Optional[str] = None
    principal_account: Optional[str] = None
    receive_asset: Optional[str] = None
