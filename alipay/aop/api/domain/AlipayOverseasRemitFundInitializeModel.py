#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasRemitFundInitializeModel(AlipayModel):
    bc_remit_id: Optional[str] = None
    compliance_mid: Optional[str] = None
    extend_info: Optional[str] = None
    quote_route_info: Optional[str] = None
    receiver_amount: Optional[str] = None
    receiver_currency: Optional[str] = None
    receiver_info: Optional[str] = None
    receiver_mid: Optional[str] = None
    remark: Optional[str] = None
    remit_purpose: Optional[str] = None
    send_date: Optional[str] = None
    sender_address: Optional[str] = None
    sender_amount: Optional[str] = None
    sender_currency: Optional[str] = None
    sender_id: Optional[str] = None
    sender_info: Optional[str] = None
    sender_mid: Optional[str] = None
    sender_nationality: Optional[str] = None
    trans_currency: Optional[str] = None
