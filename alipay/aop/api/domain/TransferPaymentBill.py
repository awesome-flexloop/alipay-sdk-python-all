#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TransferAmount import TransferAmount
from alipay.aop.api.domain.TransferPaymentItem import TransferPaymentItem
from alipay.aop.api.domain.TransferUser import TransferUser
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferPaymentBill(AlipayModel):
    account_owner: Optional[TransferUser] = None
    bill_amount: Optional[TransferAmount] = None
    bill_provide_agency: Optional[str] = None
    channel_payment_ref: Optional[str] = None
    channel_remit_time: Optional[str] = None
    expect_transfer_time: Optional[str] = None
    payment_account_no: Optional[str] = None
    payment_expiry_time: Optional[str] = None
    payment_items: Optional[List[TransferPaymentItem]] = None
    reference_goods_id: Optional[str] = None
    transfer_base_time: Optional[str] = None
