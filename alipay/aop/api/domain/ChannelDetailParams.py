#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChannelDetailParams(AlipayModel):
    card_group_name: Optional[str] = None
    credit_risk_info: Optional[str] = None
    gov_subsidy: Optional[str] = None
    inst_subsidy: Optional[str] = None
    marketing_flag: Optional[str] = None
    refuse_code: Optional[str] = None
    user_has_sign: Optional[str] = None
