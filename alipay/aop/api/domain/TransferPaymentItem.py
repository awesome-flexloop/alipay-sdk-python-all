#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TransferAmount import TransferAmount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferPaymentItem(AlipayModel):
    channel_accept_time: Optional[str] = None
    channel_remit_time: Optional[str] = None
    mandatory_payment: Optional[str] = None
    partial_allowed: Optional[str] = None
    payment_completed: Optional[str] = None
    payment_item_amount: Optional[TransferAmount] = None
    payment_item_id: Optional[str] = None
    payment_item_name: Optional[str] = None
    payment_item_type: Optional[str] = None
    payment_local_name: Optional[str] = None
