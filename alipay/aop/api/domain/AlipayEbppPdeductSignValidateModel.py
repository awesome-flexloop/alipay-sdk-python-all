#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppPdeductSignValidateModel(AlipayModel):
    agent_channel: Optional[str] = None
    agent_code: Optional[str] = None
    bill_key: Optional[str] = None
    biz_type: Optional[str] = None
    charge_inst: Optional[str] = None
    deduct_type: Optional[str] = None
    extend_field: Optional[str] = None
    notify_config: Optional[str] = None
    open_id: Optional[str] = None
    out_agreement_id: Optional[str] = None
    owner_name: Optional[str] = None
    pay_config: Optional[str] = None
    pid: Optional[str] = None
    sign_expire_date: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
