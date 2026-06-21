#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppPdeductSignConfirmModel(AlipayModel):
    agent_channel: Optional[str] = None
    agent_code: Optional[str] = None
    bill_key: Optional[str] = None
    charge_inst: Optional[str] = None
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    extend_field: Optional[str] = None
    open_id: Optional[str] = None
    out_agreement_id: Optional[str] = None
    pid: Optional[str] = None
    serial_no: Optional[str] = None
    sign_result: Optional[str] = None
    user_id: Optional[str] = None
