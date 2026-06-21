#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySupervisionFundsTransferModel(AlipayModel):
    agreement_no: Optional[str] = None
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    currency: Optional[str] = None
    out_trade_no: Optional[str] = None
    payee_account_type: Optional[str] = None
    payee_contact_line: Optional[str] = None
    payee_participant_id: Optional[str] = None
    payee_participant_name: Optional[str] = None
    payee_participant_type: Optional[str] = None
    payer_participant_id: Optional[str] = None
    payer_participant_type: Optional[str] = None
    relate_participant_id: Optional[str] = None
    relate_participant_type: Optional[str] = None
    remark: Optional[str] = None
    scene: Optional[str] = None
