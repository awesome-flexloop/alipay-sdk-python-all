#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeExtendParams(AlipayModel):
    channel_code: Optional[str] = None
    chinfo: Optional[str] = None
    insurance_subsidy_amount: Optional[str] = None
    insurance_subsidy_mode: Optional[str] = None
    insurance_subsidy_type: Optional[str] = None
    medical_card_id: Optional[str] = None
    medical_ins_card_id: Optional[str] = None
    platform_source: Optional[str] = None
    request_content: Optional[str] = None
    scene: Optional[str] = None
    sys_service_provider_id: Optional[str] = None
