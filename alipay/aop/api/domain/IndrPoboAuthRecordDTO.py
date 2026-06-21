#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IndrMoneyDTO import IndrMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrPoboAuthRecordDTO(AlipayModel):
    auth_amount: Optional[IndrMoneyDTO] = None
    auth_result: Optional[str] = None
    channel_message: Optional[str] = None
    create_time: Optional[str] = None
    mcc: Optional[str] = None
    merchant_name: Optional[str] = None
    transaction_id: Optional[str] = None
