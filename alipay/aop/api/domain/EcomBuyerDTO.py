#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcomBuyerDTO(AlipayModel):
    address: Optional[str] = None
    alipay_id: Optional[str] = None
    alipay_logon_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    bank_card_holder_name: Optional[str] = None
    bank_card_no: Optional[str] = None
    bank_id: Optional[str] = None
    bank_name: Optional[str] = None
    bill_account_type: Optional[str] = None
    buyer_agreement_premium: Optional[str] = None
    buyer_agreement_sum_insured: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_nick: Optional[str] = None
    buyer_order_count: Optional[str] = None
    buyer_order_refund_exchange_rate: Optional[str] = None
    buyer_tag_data: Optional[str] = None
    buyer_taobao_id: Optional[str] = None
    id_card_no: Optional[str] = None
    id_card_type: Optional[str] = None
    phone: Optional[str] = None
    real_name: Optional[str] = None
    user_type: Optional[str] = None
