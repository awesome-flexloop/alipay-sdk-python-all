#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FreightFlowParticipantInfo(AlipayModel):
    participant_bank_name: Optional[str] = None
    participant_customer_type: Optional[str] = None
    participant_id: Optional[str] = None
    participant_inst_code: Optional[str] = None
    participant_name: Optional[str] = None
    participant_type: Optional[str] = None
