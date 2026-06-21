#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TransferParticipantInfo import TransferParticipantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SalaryTransferInfo(AlipayModel):
    biz_scene: Optional[str] = None
    payee_info: Optional[TransferParticipantInfo] = None
    payer_info: Optional[TransferParticipantInfo] = None
    product_code: Optional[str] = None
    trans_amount: Optional[str] = None
