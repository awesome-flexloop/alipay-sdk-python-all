#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasRemitBeneficialinfoQueryModel(AlipayModel):
    base_currency: Optional[str] = None
    exchange_rate: Optional[str] = None
    extend_info: Optional[str] = None
    logon_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    receive_amount: Optional[str] = None
    receive_currency: Optional[str] = None
    receiver_first_name: Optional[str] = None
    receiver_full_name: Optional[str] = None
    receiver_last_name: Optional[str] = None
    receiver_mid: Optional[str] = None
    receiver_middle_name: Optional[str] = None
    remit_purpose: Optional[str] = None
    send_amount: Optional[str] = None
    send_country: Optional[str] = None
    send_currency: Optional[str] = None
    sender_mid: Optional[str] = None
    sender_name: Optional[str] = None
    sender_nationality: Optional[str] = None
