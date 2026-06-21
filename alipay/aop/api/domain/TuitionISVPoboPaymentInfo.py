#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionAddress import TuitionAddress
from alipay.aop.api.domain.TuitionMoneyDTO import TuitionMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionISVPoboPaymentInfo(AlipayModel):
    additional_payment_info: Optional[str] = None
    amount: Optional[TuitionMoneyDTO] = None
    card_brand: Optional[str] = None
    card_expiry_date: Optional[str] = None
    card_holder_address: Optional[TuitionAddress] = None
    card_holder_name: Optional[str] = None
    card_no: Optional[str] = None
    card_start_date: Optional[str] = None
    cvv: Optional[str] = None
    cvv_encrypted: Optional[str] = None
    pre_order_id: Optional[str] = None
    quote_price: Optional[str] = None
