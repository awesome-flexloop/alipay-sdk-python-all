#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliverInfo import DeliverInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoAutoinsprodPolicyApplyModel(AlipayModel):
    agent_no: Optional[str] = None
    bus_income_account_no: Optional[str] = None
    deliver_info: Optional[DeliverInfo] = None
    enquiry_biz_id: Optional[str] = None
    force_income_account_no: Optional[str] = None
    income_account_no: Optional[str] = None
    quote_biz_id: Optional[str] = None
    who_payed: Optional[str] = None
