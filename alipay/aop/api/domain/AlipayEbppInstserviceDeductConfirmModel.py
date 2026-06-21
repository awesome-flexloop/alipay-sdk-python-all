#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInstserviceDeductConfirmModel(AlipayModel):
    agreement_id: Optional[str] = None
    bill_key: Optional[str] = None
    biz_type: Optional[str] = None
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    extend_field: Optional[str] = None
    inst_id: Optional[str] = None
    open_id: Optional[str] = None
    out_agreement_id: Optional[str] = None
    process_id: Optional[str] = None
    result: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
